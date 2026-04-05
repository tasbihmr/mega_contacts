from odoo import models, fields, api


class HrWorkLocation(models.Model):
    _inherit = 'res.partner.bank'

    acc_sheba = fields.Char(string="شبا")
    acc_card = fields.Char(string="شماره کارت")
    