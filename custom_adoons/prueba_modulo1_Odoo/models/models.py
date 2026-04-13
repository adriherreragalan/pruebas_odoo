from odoo import models, fields

class prueba_fichaje_empleados(models.Model):
    _name = 'prueba_fichajes_empleados'
    _description = 'Prueba de modulo de fichajes de empleados'

    name = fields.Char(string="Nombre", required=True)
    description = fields.Text(string="Descripción")