from wtforms import Form, StringField, RadioField, SelectMultipleField, IntegerField, validators, widgets, SelectField, DateField
from datetime import date
class MultiCheckboxField(SelectMultipleField):
    widget = widgets.ListWidget(prefix_label=False)
    option_widget = widgets.CheckboxInput()

class PedidoForm(Form):
    nombre = StringField('Nombre', [validators.DataRequired(message='nombre es requerido')])
    direccion = StringField('Dirección', [validators.DataRequired(message='direccion es requerido')])
    telefono = StringField('Teléfono', [validators.DataRequired(message='telefono es requerido')])
    fecha_pedido = DateField('Fecha del Pedido', [
        validators.InputRequired(message='La fecha es obligatoria')
    ], format='%Y-%m-%d')
    
    tamano = RadioField('Tamaño Pizza', choices=[
        ('40', 'Chica $40'),
        ('80', 'Mediana $80'),
        ('120', 'Grande $120')
    ], default='40')
    
    ingredientes = MultiCheckboxField('Ingredientes', [
        validators.InputRequired(message='Selecciona al menos un ingrediente')
    ], choices=[
        ('10_Jamon', 'Jamón $10'),
        ('10_Piña', 'Piña $10'),
        ('10_Champiñones', 'Champiñones $10')
    ])
    
    num_pizzas = IntegerField('Num de Pizzas', [
        validators.DataRequired(message='Indica cuántas pizzas'),
        validators.NumberRange(min=1, message='Mínimo 1 pizza')
    ])

class ConsultaVentasForm(Form):
    dia_semana = SelectField('Consultar por día', choices=[
        ('', 'Selecciona un día'),
        ('Monday', 'Lunes'),
        ('Tuesday', 'Martes'),
        ('Wednesday', 'Miércoles'),
        ('Thursday', 'Jueves'),
        ('Friday', 'Viernes'),
        ('Saturday', 'Sábado'),
        ('Sunday', 'Domingo')
    ])
    mes = SelectField('Consultar por mes', choices=[
        ('', 'Selecciona un mes'),
        ('1', 'Enero'), ('2', 'Febrero'), ('3', 'Marzo'), 
        ('4', 'Abril'), ('5', 'Mayo'), ('6', 'Junio'),
        ('7', 'Julio'), ('8', 'Agosto'), ('9', 'Septiembre'),
        ('10', 'Octubre'), ('11', 'Noviembre'), ('12', 'Diciembre')
    ])