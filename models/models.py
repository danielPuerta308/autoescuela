# -*- coding: utf-8 -*-

from odoo import models, fields


class Autoescuela(models.Model):
    _name = 'autoescuela.autoescuela'
    _description = 'Permite definir las características de una autoescuela'

    name = fields.Char(string='Nombre de la autoescuela', required=True)
    domicilio = fields.Char(string='Domicilio')
    localidad = fields.Char(string='Localidad')
    provincia = fields.Char(string='Provincia')
    contacto = fields.Char(string='Contacto')

    examen_ids = fields.Many2many('autoescuela.examen', string='Exámenes')
    profesor_ids = fields.One2many('autoescuela.profesor', 'autoescuela_id', string='Profesores asignados')
    alumno_ids = fields.One2many('autoescuela.alumno', 'autoescuela_id', string='Alumnos matriculados')


class Profesor(models.Model):
    _name = 'autoescuela.profesor'
    _description = 'Permite definir las características de un profesor de autoescuela'

    name = fields.Char(string='Nombre del profesor', required=True)
    dni = fields.Char(string='DNI del profesor', required=True)
    coche = fields.Char(string='Coche del profesor')
    matricula = fields.Char(string='Matrícula del coche')
    incorporacion = fields.Date(string='Fecha de incorporación')

    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string='Autoescuela asignada')
    alumno_ids = fields.One2many('autoescuela.alumno', 'profesor_id', string='Alumnos del profesor')


class Alumno(models.Model):
    _name = 'autoescuela.alumno'
    _description = 'Permite definir las características de un alumno'

    name = fields.Char(string='Nombre del alumno', required=True)
    dni = fields.Char(string='DNI del alumno', required=True)
    domicilio = fields.Char(string='Contacto')
    matricula = fields.Char(string='Número de matrícula')

    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string='Autoescuela')
    profesor_id = fields.Many2one('autoescuela.profesor', string='Profesor habitual')
    examen_ids = fields.One2many('autoescuela.examen', 'alumno_id', string='Exámenes')


class Examen(models.Model):
    _name = 'autoescuela.examen'
    _description = 'Permite definir las características de un examen de conducir'

    name = fields.Char(string='Código del Examen', required=True)
    fecha = fields.Date(string='Fecha del Examen')
    moneda_id = fields.Many2one('res.currency', string='Moneda')
    precio = fields.Monetary(string='Precio del Examen', currency_field='moneda_id')
    clases = fields.Integer(string='Número de clases')
    carnet = fields.Char(
        string='Tipo de Carnet',
        required=True,
        help="AM = Ciclomotores (hasta 50 cc), \n"
             "A1 = Motocicletas (potencia máxima 11 kW), \n"
             "A2 = Motocicletas (potencia máxima 35 kW), \n"
             "A = Motocicletas y triciclos de motor, \n"
             "B = Automóviles (MMA hasta 3.500 kg)"
    )
    aprobado = fields.Boolean(string='Aprobado')

    autoescuela_ids = fields.Many2many('autoescuela.autoescuela', string='Autoescuelas Asociadas')
    alumno_id = fields.Many2one('autoescuela.alumno', string='Alumno a Examinar o Ya Examinado', required=True)