from odoo import models, fields


class FruteriaEmpleado(models.Model):
    _name = 'fruteria.empleado'
    _description = 'Empleado'

    name = fields.Char(string='Nombre', required=True)
    dni = fields.Char(string='DNI', required=True)
    tienda_id = fields.Many2one('fruteria.tienda', string='Tienda')
