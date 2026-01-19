from odoo import models, fields


class FruteriaTienda(models.Model):
    _name = 'fruteria.tienda'
    _description = 'Tienda'

    name = fields.Char(string='Nombre', required=True)
    direccion = fields.Char(string='Direccion')
    empleado_ids = fields.One2many('fruteria.empleado', 'tienda_id', string='Empleados')
