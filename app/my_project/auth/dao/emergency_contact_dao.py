from app.my_project.auth.domain.emergency_contact import EmergencyContact
from app import db

class EmergencyContactDAO:
    def find_all(self):
        return EmergencyContact.query.all()

    def find_by_id(self, contact_id: int):
        return EmergencyContact.query.get(contact_id)

    def create(self, contact: EmergencyContact):
        db.session.add(contact)
        db.session.commit()
        return contact

    def update(self, contact_id: int, data: dict):
        contact = self.find_by_id(contact_id)
        if contact:
            contact.watch_id = data.get('watch_id', contact.watch_id)
            contact.contact_name = data.get('contact_name', contact.contact_name)
            contact.phone_number = data.get('phone_number', contact.phone_number)
            contact.relation = data.get('relation', contact.relation)
            db.session.commit()
        return contact

    def delete(self, contact_id: int):
        contact = self.find_by_id(contact_id)
        if contact:
            db.session.delete(contact)
            db.session.commit()
            return True
        return False
