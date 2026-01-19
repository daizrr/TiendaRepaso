from odoo import models, fields


class FruteriaFruta(models.Model):
    _name = 'fruteria.fruita'  # BUG: debería ser fruteria.fruta
    _description = 'Fruta'

    name = fields.Char(string='Nombre', required=True)
    precio = fields.Float(string='Precio', required=True)
    stock = fields.Integer(string='Stock', default=0)
