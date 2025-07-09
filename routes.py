from flask import render_template, request, redirect, url_for, flash, jsonify
from app import app, db
from models import Contact, Deal, Interaction
from forms import ContactForm, DealForm, InteractionForm
from sqlalchemy import or_

@app.route('/')
def dashboard():
    # Get summary statistics
    total_contacts = Contact.query.count()
    total_deals = Deal.query.count()
    won_deals = Deal.query.filter_by(status='Won').count()
    
    # Recent activity
    recent_contacts = Contact.query.order_by(Contact.created_at.desc()).limit(5).all()
    recent_deals = Deal.query.order_by(Deal.created_at.desc()).limit(5).all()
    recent_interactions = Interaction.query.order_by(Interaction.created_at.desc()).limit(10).all()
    
    return render_template('dashboard.html',
                         total_contacts=total_contacts,
                         total_deals=total_deals,
                         won_deals=won_deals,
                         recent_contacts=recent_contacts,
                         recent_deals=recent_deals,
                         recent_interactions=recent_interactions)

@app.route('/contacts')
def contacts():
    search = request.args.get('search', '')
    if search:
        contacts = Contact.query.filter(
            or_(Contact.name.contains(search),
                Contact.email.contains(search),
                Contact.company.contains(search))
        ).all()
    else:
        contacts = Contact.query.order_by(Contact.created_at.desc()).all()
    
    return render_template('contacts.html', contacts=contacts, search=search)

@app.route('/contacts/new', methods=['GET', 'POST'])
def new_contact():
    form = ContactForm()
    if form.validate_on_submit():
        contact = Contact(
            name=form.name.data,
            email=form.email.data,
            company=form.company.data,
            phone=form.phone.data
        )
        db.session.add(contact)
        db.session.commit()
        flash('Contact created successfully!', 'success')
        return redirect(url_for('contacts'))
    
    return render_template('contact_form.html', form=form, title='New Contact')

@app.route('/contacts/<int:id>/edit', methods=['GET', 'POST'])
def edit_contact(id):
    contact = Contact.query.get_or_404(id)
    form = ContactForm(obj=contact)
    
    if form.validate_on_submit():
        contact.name = form.name.data
        contact.email = form.email.data
        contact.company = form.company.data
        contact.phone = form.phone.data
        db.session.commit()
        flash('Contact updated successfully!', 'success')
        return redirect(url_for('contacts'))
    
    return render_template('contact_form.html', form=form, title='Edit Contact', contact=contact)

@app.route('/contacts/<int:id>/delete', methods=['POST'])
def delete_contact(id):
    contact = Contact.query.get_or_404(id)
    db.session.delete(contact)
    db.session.commit()
    flash('Contact deleted successfully!', 'success')
    return redirect(url_for('contacts'))

@app.route('/deals')
def deals():
    status_filter = request.args.get('status', '')
    search = request.args.get('search', '')
    
    query = Deal.query
    if status_filter:
        query = query.filter_by(status=status_filter)
    if search:
        query = query.join(Contact).filter(
            or_(Deal.title.contains(search),
                Contact.name.contains(search),
                Contact.company.contains(search))
        )
    
    deals = query.order_by(Deal.created_at.desc()).all()
    return render_template('deals.html', deals=deals, status_filter=status_filter, search=search)

@app.route('/deals/new', methods=['GET', 'POST'])
def new_deal():
    form = DealForm()
    if form.validate_on_submit():
        deal = Deal(
            title=form.title.data,
            description=form.description.data,
            value=form.value.data,
            status=form.status.data,
            contact_id=form.contact_id.data
        )
        db.session.add(deal)
        db.session.commit()
        flash('Deal created successfully!', 'success')
        return redirect(url_for('deals'))
    
    return render_template('deal_form.html', form=form, title='New Deal')

@app.route('/deals/<int:id>/edit', methods=['GET', 'POST'])
def edit_deal(id):
    deal = Deal.query.get_or_404(id)
    form = DealForm(obj=deal)
    
    if form.validate_on_submit():
        deal.title = form.title.data
        deal.description = form.description.data
        deal.value = form.value.data
        deal.status = form.status.data
        deal.contact_id = form.contact_id.data
        db.session.commit()
        flash('Deal updated successfully!', 'success')
        return redirect(url_for('deals'))
    
    return render_template('deal_form.html', form=form, title='Edit Deal', deal=deal)

@app.route('/deals/<int:id>/delete', methods=['POST'])
def delete_deal(id):
    deal = Deal.query.get_or_404(id)
    db.session.delete(deal)
    db.session.commit()
    flash('Deal deleted successfully!', 'success')
    return redirect(url_for('deals'))

@app.route('/interactions')
def interactions():
    search = request.args.get('search', '')
    type_filter = request.args.get('type', '')
    
    query = Interaction.query
    if type_filter:
        query = query.filter_by(type=type_filter)
    if search:
        query = query.filter(
            or_(Interaction.subject.contains(search),
                Interaction.notes.contains(search))
        )
    
    interactions = query.order_by(Interaction.created_at.desc()).all()
    return render_template('interactions.html', interactions=interactions, type_filter=type_filter, search=search)

@app.route('/interactions/new', methods=['GET', 'POST'])
def new_interaction():
    form = InteractionForm()
    if form.validate_on_submit():
        interaction = Interaction(
            type=form.type.data,
            subject=form.subject.data,
            notes=form.notes.data,
            contact_id=form.contact_id.data if form.contact_id.data else None,
            deal_id=form.deal_id.data if form.deal_id.data else None
        )
        db.session.add(interaction)
        db.session.commit()
        flash('Interaction logged successfully!', 'success')
        return redirect(url_for('interactions'))
    
    return render_template('interaction_form.html', form=form, title='New Interaction')

@app.route('/interactions/<int:id>/delete', methods=['POST'])
def delete_interaction(id):
    interaction = Interaction.query.get_or_404(id)
    db.session.delete(interaction)
    db.session.commit()
    flash('Interaction deleted successfully!', 'success')
    return redirect(url_for('interactions'))
