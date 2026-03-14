from flask import render_template, request
from models import db, Cliente, Pedido, DetallePedido
import forms
from . import consultas_bp 
from sqlalchemy.orm import joinedload 

@consultas_bp.route("/consultas", methods=['GET', 'POST'])
def indexConsultas():
    form = forms.ConsultaVentasForm(request.form)
    pedidos = []
    total_acumulado = 0
    filtro_aplicado = ""

    if request.method == 'POST':
        query = db.session.query(Pedido, Cliente).join(Cliente, Pedido.id_cliente == Cliente.id_cliente)
        
        if form.dia_semana.data:
            mapping = {
                'Monday': '0', 'Tuesday': '1', 'Wednesday': '2', 
                'Thursday': '3', 'Friday': '4', 'Saturday': '5', 'Sunday': '6'
            }
            dia_num = mapping.get(form.dia_semana.data)
            query = query.filter(db.func.weekday(Pedido.fecha) == dia_num)
            filtro_aplicado = f"Día: {form.dia_semana.data}"
            
        elif form.mes.data:
            mes_buscado = int(form.mes.data)
            query = query.filter(db.func.month(Pedido.fecha) == mes_buscado)
            
            meses_nombres = {
                '1': 'Enero', '2': 'Febrero', '3': 'Marzo', '4': 'Abril',
                '5': 'Mayo', '6': 'Junio', '7': 'Julio', '8': 'Agosto',
                '9': 'Septiembre', '10': 'Octubre', '11': 'Noviembre', '12': 'Diciembre'
            }
            filtro_aplicado = f"Mes: {meses_nombres.get(form.mes.data, '')}"

        pedidos = query.all()
        total_acumulado = sum(p[0].total for p in pedidos) if pedidos else 0

    return render_template("consultas/consultas.html",form=form,pedidos=pedidos,total=total_acumulado,filtro=filtro_aplicado)

@consultas_bp.route("/detalles/<int:id>", methods=['GET'])
def consultaDetalles(id):
    pedido = Pedido.query.get_or_404(id)
    return render_template("consultas/detalles.html", pedido=pedido)