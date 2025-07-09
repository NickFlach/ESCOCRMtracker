from datetime import datetime
from app import db
from sqlalchemy import String, Text, DateTime, Integer, ForeignKey
from sqlalchemy.orm import relationship

class Contact(db.Model):
    __tablename__ = 'contacts'
    
    id = db.Column(Integer, primary_key=True)
    name = db.Column(String(100), nullable=False)
    email = db.Column(String(120), unique=True, nullable=False)
    company = db.Column(String(100), nullable=True)
    phone = db.Column(String(20), nullable=True)
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    deals = relationship('Deal', back_populates='contact', cascade='all, delete-orphan')
    interactions = relationship('Interaction', back_populates='contact', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Contact {self.name}>'

class Deal(db.Model):
    __tablename__ = 'deals'
    
    id = db.Column(Integer, primary_key=True)
    title = db.Column(String(200), nullable=False)
    description = db.Column(Text, nullable=True)
    value = db.Column(db.Numeric(10, 2), nullable=True)
    status = db.Column(String(20), nullable=False, default='Prospect')  # Prospect, Proposal Sent, Won, Lost
    contact_id = db.Column(Integer, ForeignKey('contacts.id'), nullable=False)
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    contact = relationship('Contact', back_populates='deals')
    interactions = relationship('Interaction', back_populates='deal', cascade='all, delete-orphan')
    
    @property
    def status_class(self):
        status_classes = {
            'Prospect': 'info',
            'Proposal Sent': 'warning',
            'Won': 'success',
            'Lost': 'danger'
        }
        return status_classes.get(self.status, 'secondary')
    
    def __repr__(self):
        return f'<Deal {self.title}>'

class Interaction(db.Model):
    __tablename__ = 'interactions'
    
    id = db.Column(Integer, primary_key=True)
    type = db.Column(String(50), nullable=False)  # Call, Email, Meeting, Note
    subject = db.Column(String(200), nullable=False)
    notes = db.Column(Text, nullable=True)
    contact_id = db.Column(Integer, ForeignKey('contacts.id'), nullable=True)
    deal_id = db.Column(Integer, ForeignKey('deals.id'), nullable=True)
    created_at = db.Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    contact = relationship('Contact', back_populates='interactions')
    deal = relationship('Deal', back_populates='interactions')
    
    def __repr__(self):
        return f'<Interaction {self.subject}>'
