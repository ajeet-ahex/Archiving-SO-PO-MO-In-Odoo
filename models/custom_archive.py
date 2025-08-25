from odoo import models, fields

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    active = fields.Boolean(default=True)

class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    active = fields.Boolean(default=True)

class ManufacturingOrder(models.Model):
    _inherit = 'mrp.production'

    active = fields.Boolean(default=True)
