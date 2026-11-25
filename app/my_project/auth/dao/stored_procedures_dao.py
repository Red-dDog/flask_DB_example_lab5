from app import db

class StoredProceduresDAO:
    def insert_feature(self, feature_name: str, description: str):
        conn = db.engine.raw_connection()
        try:
            cursor = conn.cursor()
            cursor.callproc("sp_insert_feature", [feature_name, description])
            conn.commit()
            cursor.close()
        finally:
            conn.close()

    def link_model_and_feature(self, brand: str, model_name: str, feature_name: str):
        conn = db.engine.raw_connection()
        try:
            cursor = conn.cursor()
            cursor.callproc("sp_link_model_and_feature", [brand, model_name, feature_name])
            conn.commit()
            cursor.close()
        finally:
            conn.close()

    def insert_10_noname_features(self):
        conn = db.engine.raw_connection()
        try:
            cursor = conn.cursor()
            cursor.callproc("sp_insert_10_noname_features")
            conn.commit()
            cursor.close()
        finally:
            conn.close()

    def get_avg_alert_criticality(self):
        conn = db.engine.raw_connection()
        try:
            cursor = conn.cursor()
            cursor.callproc("sp_get_avg_alert_criticality")
            result = None
            for res in cursor.stored_results():
                result = res.fetchone()
            cursor.close()
            return float(result[0]) if result and result[0] is not None else 0.0
        finally:
            conn.close()

    def split_features_randomly(self):
        conn = db.engine.raw_connection()
        try:
            cursor = conn.cursor()
            cursor.callproc("sp_split_features_randomly")
            result = None
            for res in cursor.stored_results():
                result = res.fetchone()
            conn.commit()
            cursor.close()
            if result:
                return {"created_table_1": result[0], "created_table_2": result[1]}
            return {}
        finally:
            conn.close()