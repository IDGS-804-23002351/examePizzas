from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models import db, Cliente, Pedido, DetallePedido, Pizza
import forms
from datetime import datetime, time

pizzas = Blueprint('pizzas', __name__)

@pizzas.route("/pizzas", methods=['GET', 'POST'])
def indexPizzas():
    data_cliente = session.get('data_cliente', {})
    
    if data_cliente.get('fecha_pedido') and isinstance(data_cliente['fecha_pedido'], str):
        try:
            data_cliente['fecha_pedido'] = datetime.strptime(data_cliente['fecha_pedido'], '%Y-%m-%d').date()
        except ValueError:
            data_cliente['fecha_pedido'] = None

    form = forms.PedidoForm(request.form if request.method == 'POST' else None, data=data_cliente)
    
    if request.method == 'GET' and 'ingredientes' in data_cliente:
        form.ingredientes.data = data_cliente['ingredientes']

    if 'carrito' not in session:
        session['carrito'] = []

    if request.method == 'POST':
        btn = request.form.get('btn')
        
        session['data_cliente'] = {
            'nombre': form.nombre.data,
            'direccion': form.direccion.data,
            'telefono': form.telefono.data,
            'fecha_pedido': form.fecha_pedido.data.strftime('%Y-%m-%d') if form.fecha_pedido.data else None,
            'ingredientes': request.form.getlist('ingredientes'),
            'num_pizzas': form.num_pizzas.data,
            'tamano': form.tamano.data
        }

        if btn == 'agregar':
            if form.validate():
                precio_tamano = float(form.tamano.data)
                num_ing = len(form.ingredientes.data)
                subtotal = (precio_tamano + (num_ing * 10)) * form.num_pizzas.data
                
                nueva_pizza = {
                    'id': len(session['carrito']),
                    'tamano_txt': dict(form.tamano.choices).get(form.tamano.data),
                    'ingredientes': ", ".join([i.split('_')[1] if '_' in i else i for i in form.ingredientes.data]),
                    'cantidad': form.num_pizzas.data,
                    'subtotal': subtotal
                }
                
                carrito = session['carrito']
                carrito.append(nueva_pizza)
                session['carrito'] = carrito
                return redirect(url_for('pizzas.indexPizzas'))

        if btn == 'terminar':
            if session.get('carrito') and form.validate():
                try:
                    cliente = Cliente(nombre=form.nombre.data, direccion=form.direccion.data, telefono=form.telefono.data)
                    db.session.add(cliente)
                    db.session.flush() 

                    total_p = sum(item['subtotal'] for item in session['carrito'])
                    nuevo_pedido = Pedido(id_cliente=cliente.id_cliente, fecha=datetime.now(), total=total_p)
                    db.session.add(nuevo_pedido)
                    db.session.flush()

                    for item in session['carrito']:
                        nueva_piz_db = Pizza(tamano=item['tamano_txt'], ingredientes=item['ingredientes'], precio=item['subtotal']/item['cantidad'])
                        db.session.add(nueva_piz_db)
                        db.session.flush()

                        nuevo_detalle = DetallePedido(id_pedido=nuevo_pedido.id_pedido, id_pizza=nueva_piz_db.id_pizza, cantidad=item['cantidad'], subtotal=item['subtotal'])
                        db.session.add(nuevo_detalle)

                    db.session.commit() 
                    session.pop('carrito', None)
                except Exception as e:
                    db.session.rollback()
                
                return redirect(url_for('pizzas.indexPizzas'))
    hoy = datetime.now().date()
    inicio_dia = datetime.combine(hoy, time.min)
    fin_dia = datetime.combine(hoy, time.max)
    pedidos_hoy = db.session.query(Pedido, Cliente).join(Cliente).filter(Pedido.fecha >= inicio_dia, Pedido.fecha <= fin_dia).all()
    
    ventas_dia_list = [{'nombre': c.nombre, 'total': p.total} for p, c in pedidos_hoy]
    total_acumulado = sum(v['total'] for v in ventas_dia_list)

    return render_template("pizzas/pizzas.html", 
                           forms=form, 
                           carrito=session.get('carrito', []), 
                           ventas_dia=ventas_dia_list, 
                           total_dia=total_acumulado)

@pizzas.route("/quitar/<int:id>")
def quitar(id):
    carrito = session.get('carrito', [])
    if 0 <= id < len(carrito):
        carrito.pop(id)
        session['carrito'] = carrito
        session.modified = True
    return redirect(url_for('pizzas.indexPizzas'))