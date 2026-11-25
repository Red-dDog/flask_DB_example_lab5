from app.my_project.auth.dao.emergency_contact_dao import EmergencyContactDAO
from app.my_project.auth.domain.emergency_contact import EmergencyContact

class EmergencyContactService:
    def __init__(self):
        self.dao = EmergencyContactDAO()

    def get_all(self):
        return [c.put_into_dto() for c in self.dao.find_all()]

    def get_by_id(self, contact_id: int):
        c = self.dao.find_by_id(contact_id)
        return c.put_into_dto() if c else None

    def create(self, data: dict):
        new_contact = EmergencyContact(
            watch_id=data.get('watch_id'),
            contact_name=data.get('contact_name'),
            phone_number=data.get('phone_number'),
            relation=data.get('relation')
        )
        return self.dao.create(new_contact).put_into_dto()

    def update(self, contact_id: int, data: dict):
        updated = self.dao.update(contact_id, data)
        return updated.put_into_dto() if updated else None

    def delete(self, contact_id: int):
        return self.dao.delete(contact_id)
