USE smartwatch_db;

-- ============================================================================
-- 1. Додаткова таблиця 1:M без фізичного FOREIGN KEY та тригери цілісності
-- ============================================================================

CREATE TABLE IF NOT EXISTS watch_notes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    watch_id INT NOT NULL,
    note_text VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

DROP TRIGGER IF EXISTS trg_watch_notes_before_insert;
DROP TRIGGER IF EXISTS trg_watch_notes_before_update;
DROP TRIGGER IF EXISTS trg_watches_before_delete_notes;

DELIMITER //

-- Перевірка перед вставкою в watch_notes
CREATE TRIGGER trg_watch_notes_before_insert
BEFORE INSERT ON watch_notes
FOR EACH ROW
BEGIN
    IF NOT EXISTS (SELECT 1 FROM watches WHERE id = NEW.watch_id) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Помилка цілісності: годинника з таким watch_id не існує';
    END IF;
END //

-- Перевірка перед оновленням watch_id у watch_notes
CREATE TRIGGER trg_watch_notes_before_update
BEFORE UPDATE ON watch_notes
FOR EACH ROW
BEGIN
    IF NOT EXISTS (SELECT 1 FROM watches WHERE id = NEW.watch_id) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Помилка цілісності: неможливо прив’язати до неіснуючого watch_id';
    END IF;
END //

-- Заборона видалення годинника, якщо для нього є нотатки
CREATE TRIGGER trg_watches_before_delete_notes
BEFORE DELETE ON watches
FOR EACH ROW
BEGIN
    IF EXISTS (SELECT 1 FROM watch_notes WHERE watch_id = OLD.id) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Помилка цілісності: спочатку видаліть нотатки цього годинника';
    END IF;
END //

DELIMITER ;

-- ============================================================================
-- 2. Збережені процедури та користувацька функція (UDF)
-- ============================================================================

DROP PROCEDURE IF EXISTS sp_insert_feature;
DROP PROCEDURE IF EXISTS sp_link_model_and_feature;
DROP PROCEDURE IF EXISTS sp_insert_10_noname_features;
DROP FUNCTION IF EXISTS fn_avg_alert_criticality;
DROP PROCEDURE IF EXISTS sp_get_avg_alert_criticality;
DROP PROCEDURE IF EXISTS sp_split_features_randomly;

DELIMITER //

-- 2.1. Параметризована вставка у таблицю features
CREATE PROCEDURE sp_insert_feature(
    IN p_feature_name VARCHAR(50),
    IN p_description TEXT
)
BEGIN
    INSERT INTO features (feature_name, description)
    VALUES (p_feature_name, p_description);
END //

-- 2.2. Реалізація зв'язку M:M за текстовими значеннями (brand, model_name, feature_name)
CREATE PROCEDURE sp_link_model_and_feature(
    IN p_brand VARCHAR(50),
    IN p_model_name VARCHAR(100),
    IN p_feature_name VARCHAR(50)
)
BEGIN
    DECLARE v_model_id INT;
    DECLARE v_feature_id INT;

    SELECT id INTO v_model_id
    FROM watch_models
    WHERE brand = p_brand AND model_name = p_model_name
    LIMIT 1;

    SELECT id INTO v_feature_id
    FROM features
    WHERE feature_name = p_feature_name
    LIMIT 1;

    IF v_model_id IS NULL OR v_feature_id IS NULL THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Модель або функцію з такими назвами не знайдено';
    ELSE
        INSERT IGNORE INTO watch_model_features (model_id, feature_id)
        VALUES (v_model_id, v_feature_id);
    END IF;
END //

-- 2.3. Пакетна вставка 10 рядків у форматі Noname<№> (з автопродовженням нумерації)
CREATE PROCEDURE sp_insert_10_noname_features()
BEGIN
    DECLARE start_num INT DEFAULT 0;
    DECLARE i INT DEFAULT 1;

    SELECT COALESCE(
        MAX(CAST(SUBSTRING(feature_name, 7) AS UNSIGNED)), 0
    ) INTO start_num
    FROM features
    WHERE feature_name REGEXP '^Noname[0-9]+$';

    WHILE i <= 10 DO
        INSERT INTO features (feature_name, description)
        VALUES (CONCAT('Noname', start_num + i), CONCAT('Auto-generated feature #', start_num + i));
        SET i = i + 1;
    END WHILE;
END //

-- 2.4. Користувацька функція UDF (AVG) та процедура, що викликає її у SELECT
CREATE FUNCTION fn_avg_alert_criticality()
RETURNS DECIMAL(10,2)
DETERMINISTIC
READS SQL DATA
BEGIN
    DECLARE avg_val DECIMAL(10,2);
    SELECT AVG(criticality_level) INTO avg_val FROM alert_types;
    RETURN IFNULL(avg_val, 0);
END //

CREATE PROCEDURE sp_get_avg_alert_criticality()
BEGIN
    SELECT fn_avg_alert_criticality() AS avg_criticality_level;
END //

-- 2.5. Процедура з курсором: динамічне створення 2 таблиць зі штампом часу та випадковий розподіл рядків
CREATE PROCEDURE sp_split_features_randomly()
BEGIN
    DECLARE done INT DEFAULT FALSE;
    DECLARE v_name VARCHAR(50);
    DECLARE v_desc TEXT;
    DECLARE v_timestamp VARCHAR(20);
    DECLARE v_table1 VARCHAR(64);
    DECLARE v_table2 VARCHAR(64);

    DECLARE cur CURSOR FOR SELECT feature_name, description FROM features;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;

    SET v_timestamp = DATE_FORMAT(NOW(), '%Y%m%d_%H%i%s');
    SET v_table1 = CONCAT('features_part1_', v_timestamp);
    SET v_table2 = CONCAT('features_part2_', v_timestamp);

    SET @sql1 = CONCAT('CREATE TABLE ', v_table1, ' LIKE features');
    PREPARE stmt1 FROM @sql1;
    EXECUTE stmt1;
    DEALLOCATE PREPARE stmt1;

    SET @sql2 = CONCAT('CREATE TABLE ', v_table2, ' LIKE features');
    PREPARE stmt2 FROM @sql2;
    EXECUTE stmt2;
    DEALLOCATE PREPARE stmt2;

    OPEN cur;
    read_loop: LOOP
        FETCH cur INTO v_name, v_desc;
        IF done THEN
            LEAVE read_loop;
        END IF;

        IF RAND() < 0.5 THEN
            SET @ins = CONCAT('INSERT INTO ', v_table1, ' (feature_name, description) VALUES (?, ?)');
        ELSE
            SET @ins = CONCAT('INSERT INTO ', v_table2, ' (feature_name, description) VALUES (?, ?)');
        END IF;

        SET @p_name = v_name;
        SET @p_desc = v_desc;
        PREPARE stmt_ins FROM @ins;
        EXECUTE stmt_ins USING @p_name, @p_desc;
        DEALLOCATE PREPARE stmt_ins;
    END LOOP;
    CLOSE cur;

    SELECT v_table1 AS created_table_1, v_table2 AS created_table_2;
END //

DELIMITER ;

-- ============================================================================
-- 3. Додаткові довільні тригери та таблиця журналювання видалень
-- ============================================================================

CREATE TABLE IF NOT EXISTS deleted_addresses_log (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    deleted_address_id INT,
    city VARCHAR(50),
    street VARCHAR(100),
    building VARCHAR(20),
    deleted_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

DROP TRIGGER IF EXISTS trg_watches_no_double_zero;
DROP TRIGGER IF EXISTS trg_watches_no_double_zero_update;
DROP TRIGGER IF EXISTS trg_forbid_delete_alert_history;
DROP TRIGGER IF EXISTS trg_log_address_delete;

DELIMITER //

-- 3.1. Заборона серійного номера, що закінчується на '00' (INSERT та UPDATE)
CREATE TRIGGER trg_watches_no_double_zero
BEFORE INSERT ON watches
FOR EACH ROW
BEGIN
    IF RIGHT(NEW.serial_number, 2) = '00' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Серійний номер годинника не може закінчуватися на 00';
    END IF;
END //

CREATE TRIGGER trg_watches_no_double_zero_update
BEFORE UPDATE ON watches
FOR EACH ROW
BEGIN
    IF RIGHT(NEW.serial_number, 2) = '00' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Серійний номер годинника не може закінчуватися на 00';
    END IF;
END //

-- 3.2. Заборона видалення записів з історії сповіщень
CREATE TRIGGER trg_forbid_delete_alert_history
BEFORE DELETE ON alert_history
FOR EACH ROW
BEGIN
    SIGNAL SQLSTATE '45000'
    SET MESSAGE_TEXT = 'Видалення записів з історії сповіщень (alert_history) заборонено';
END //

-- 3.3. Журналювання видалених адрес зі штампом часу
CREATE TRIGGER trg_log_address_delete
AFTER DELETE ON addresses
FOR EACH ROW
BEGIN
    INSERT INTO deleted_addresses_log (deleted_address_id, city, street, building)
    VALUES (OLD.id, OLD.city, OLD.street, OLD.building);
END //

DELIMITER ;
