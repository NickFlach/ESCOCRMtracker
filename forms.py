from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, DecimalField, HiddenField
from wtforms.validators import DataRequired, Email, Optional, NumberRange
from models import Contact, Deal

class ContactForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    company = StringField('Company', validators=[Optional()])
    phone = StringField('Phone', validators=[Optional()])

class DealForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired()])
    description = TextAreaField('Description', validators=[Optional()])
    value = DecimalField('Value', validators=[Optional(), NumberRange(min=0)])
    status = SelectField('Status', choices=[
        ('Prospect', 'Prospect'),
        ('Proposal Sent', 'Proposal Sent'),
        ('Won', 'Won'),
        ('Lost', 'Lost')
    ], validators=[DataRequired()])
    contact_id = SelectField('Contact', coerce=int, validators=[DataRequired()])
    
    def __init__(self, *args, **kwargs):
        super(DealForm, self).__init__(*args, **kwargs)
        from models import Contact
        self.contact_id.choices = [(c.id, f"{c.name} ({c.company})") for c in Contact.query.all()]

class InteractionForm(FlaskForm):
    type = SelectField('Type', choices=[
        ('Call', 'Phone Call'),
        ('Email', 'Email'),
        ('Meeting', 'Meeting'),
        ('Note', 'Note')
    ], validators=[DataRequired()])
    subject = StringField('Subject', validators=[DataRequired()])
    notes = TextAreaField('Notes', validators=[Optional()])
    contact_id = SelectField('Contact', coerce=int, validators=[Optional()])
    deal_id = SelectField('Deal', coerce=int, validators=[Optional()])
    
    def __init__(self, *args, **kwargs):
        super(InteractionForm, self).__init__(*args, **kwargs)
        from models import Contact, Deal
        self.contact_id.choices = [('', 'Select Contact')] + [(c.id, f"{c.name} ({c.company})") for c in Contact.query.all()]
        self.deal_id.choices = [('', 'Select Deal')] + [(d.id, f"{d.title}") for d in Deal.query.all()]
