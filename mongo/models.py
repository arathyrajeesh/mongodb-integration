from mongoengine import Document, StringField, IntField

class Students(Document):
    name = StringField(required=True, max_length=100)
    age = IntField(required=True)
