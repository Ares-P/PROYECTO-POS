from flask import jsonify, request
from Services.PedidoServices import PedidoServices


class PedidoControllers:

    @staticmethod
    def _validar_datos(data, requeridos):
        """Comprueba que el cuerpo sea un JSON válido y que tenga los campos obligatorios."""
        if not data or not isinstance(data, dict):
            return None, jsonify({"mensaje": "El cuerpo está vacío o no contiene un JSON válido", "status": "error"}), 400

        falta = [
            campo for campo in requeridos
            if campo not in data
            or data[campo] is None
            or (isinstance(data[campo], str) and not data[campo].strip())
        ]

        if falta:
            return None, jsonify({"mensaje": f"Faltan parámetros obligatorios: {falta}", "status": "error"}), 400

        return data, None, None

    @staticmethod
    def consult():
        try:
            data = PedidoServices.consult()
            return jsonify({"mensaje": data, "total": len(data), "status": "ok"}), 200
        except Exception as e:
            return jsonify({"mensaje": "Error al consultar", "error": str(e), "status": "error"}), 500

    @staticmethod
    def create():
        try:
            data, error, status_code = PedidoControllers._validar_datos(
                request.get_json(silent=True), ['descuento', 'impuesto', 'total', 'fecha_hora', 'numero_orden', 'metodo_entrega', 'subtotal', 'usu_id', 'mes_id', 'est_ped_id']
            )
            if error:
                return error, status_code

            nuevo = PedidoServices.add(data)
            return jsonify({"mensaje": "Se registró pedido correctamente", "data": nuevo, "status": "ok"}), 201
        except Exception as e:
            return jsonify({"mensaje": "Error al registrar pedido", "error": str(e), "status": "error"}), 500

    @staticmethod
    def update(uuid):
        try:
            data, error, status_code = PedidoControllers._validar_datos(
                request.get_json(silent=True), ['descuento', 'impuesto', 'total', 'fecha_hora', 'numero_orden', 'metodo_entrega', 'subtotal', 'usu_id', 'mes_id', 'est_ped_id']
            )
            if error:
                return error, status_code

            resultado = PedidoServices.update(uuid, data)
            if resultado is None or resultado == 404:
                return jsonify({"mensaje": "No se encontró pedido", "status": "error"}), 404

            return jsonify({"mensaje": "Pedido actualizado correctamente", "data": resultado, "status": "ok"}), 200
        except Exception as e:
            return jsonify({"mensaje": "Error al actualizar pedido", "error": str(e), "status": "error"}), 500

    @staticmethod
    def delete(uuid):
        try:
            resultado = PedidoServices.delete(uuid)
            if resultado == 404 or resultado == 0:
                return jsonify({"mensaje": "No se encontró pedido", "status": "error"}), 404

            return jsonify({"mensaje": "Pedido eliminado correctamente", "status": "ok"}), 200
        except Exception as e:
            return jsonify({"mensaje": "Error al eliminar pedido", "error": str(e), "status": "error"}), 500
