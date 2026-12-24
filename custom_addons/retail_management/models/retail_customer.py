from odoo import models, fields

class RetailCustomer(models.Model):
    _name = 'retail.customer'
    _description = 'Retail Customer'

    name = fields.Char(required=True)
    email = fields.Char(required=True)
    phone = fields.Char(required=True)
    address = fields.Char(required=True)
    city = fields.Char(required=True)
    state = fields.Char(required=True)
    zipcode = fields.Char(required=True)

