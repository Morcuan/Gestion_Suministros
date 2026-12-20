# ------------------------------------------------------------
# Módulo: db_init.py
# Limpieza y reinicialización de la base de datos
# Gestión Suministros 2.0
# ------------------------------------------------------------
# Este módulo recibe la CONEXIÓN completa (conn)
# y crea su propio cursor interno.
# Los mensajes se emiten mediante un callback (log_cb) para
# integrarse con la interfaz gráfica (PySide6) o loggers.
# ------------------------------------------------------------

from __future__ import annotations

from typing import Callable, Optional

from PySide6.QtCore import QObject, Qt, QThread, Signal
from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QDoubleSpinBox,
    QFormLayout,
    QLabel,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

LogCallback = Optional[Callable[[str, str], None]]

TABLAS_A_VACIAR = [
    "companias",
    "contratos_energia",
    "contratos_energia_test",
    "contratos_gastos",
    "contratos_gastos_test",
    "contratos_identificacion",
    "contratos_identificacion_test",
    "estadisticas_mensuales",
    "factura_calculos",
    "factura_calculos_test",
    "facturas",
    "facturas_test",
    "saldo_cloud",
    "saldo_cloud_test",
]

MENSAJE_SALDO_CLOUD = (
    "SALDO INICIAL CLOUD. Este saldo se refiere al posible saldo que hubiera "
    "pendiente de compensar generado antes de utilizar esta aplicacion. "
    "UNICAMENTE introducir saldo por compensacion de excedentes generados "
    "en anteriores facturas."
)


def _log(log_cb: LogCallback, nivel: str, mensaje: str) -> None:
    if callable(log_cb):
        log_cb(nivel, mensaje)


def limpiar_tablas(cursor, log_cb: LogCallback = None) -> None:
    for tabla in TABLAS_A_VACIAR:
        try:
            cursor.execute(f"DELETE FROM {tabla};")
            _log(log_cb, "ok", f"Registros eliminados en {tabla}")
        except Exception as e:
            _log(log_cb, "warn", f"No se pudo vaciar {tabla}: {e}")


def reiniciar_secuencias(cursor, log_cb: LogCallback = None) -> None:
    try:
        cursor.execute("DELETE FROM sqlite_sequence;")
        _log(log_cb, "ok", "Secuencias reiniciadas")

        # sqlite_sequence no garantiza restricción UNIQUE/PRIMARY KEY para ON CONFLICT;
        # INSERT OR REPLACE evita el error en SQLite.
        cursor.execute("""
            INSERT OR REPLACE INTO sqlite_sequence (name, seq)
            VALUES ('contratos_identificacion_test', 900000);
            """)
        _log(log_cb, "ok", "contratos_identificacion_test inicializado a 900000")
    except Exception as e:
        _log(log_cb, "error", f"Error reiniciando secuencias: {e}")
        raise


def inicializar_saldos(
    cursor, saldo_inicial: float, log_cb: LogCallback = None
) -> None:
    try:
        cursor.execute("DELETE FROM saldo_cloud;")
        cursor.execute(
            "INSERT INTO saldo_cloud (ncontrato, saldo) VALUES (1, ?);",
            (saldo_inicial,),
        )
        _log(log_cb, "ok", "saldo_cloud inicializado")
    except Exception as e:
        _log(log_cb, "error", f"Error inicializando saldo_cloud: {e}")
        raise

    try:
        cursor.execute("DELETE FROM saldo_cloud_inicial_test;")
        cursor.execute(
            """
            INSERT INTO saldo_cloud_inicial_test (id, saldo_inicial, fecha)
            VALUES (1, ?, DATE('now'));
            """,
            (saldo_inicial,),
        )
        _log(log_cb, "ok", "saldo_cloud_inicial_test inicializado")
    except Exception as e:
        _log(log_cb, "error", f"Error inicializando saldo_cloud_inicial_test: {e}")
        raise


def ejecutar_limpieza(conn, saldo_inicial: float, log_cb: LogCallback = None) -> None:
    _log(log_cb, "info", "=== INICIO LIMPIEZA BD ===")

    cursor = conn.cursor()
    try:
        limpiar_tablas(cursor, log_cb=log_cb)
        reiniciar_secuencias(cursor, log_cb=log_cb)
        inicializar_saldos(cursor, saldo_inicial, log_cb=log_cb)
        conn.commit()
        _log(log_cb, "info", "=== LIMPIEZA COMPLETADA ===")
    except Exception:
        conn.rollback()
        _log(log_cb, "error", "Limpieza revertida por error")
        raise


class DialogoSaldoInicial(QDialog):
    def __init__(self, parent: Optional[QWidget] = None, valor_defecto: float = 0.0):
        super().__init__(parent)
        self.setWindowTitle("Saldo inicial Cloud")
        self.setMinimumWidth(480)

        layout = QVBoxLayout(self)

        lbl_aviso = QLabel(MENSAJE_SALDO_CLOUD)
        lbl_aviso.setWordWrap(True)
        lbl_aviso.setTextInteractionFlags(Qt.TextSelectableByMouse)
        layout.addWidget(lbl_aviso)

        form = QFormLayout()
        self.spin_saldo = QDoubleSpinBox()
        self.spin_saldo.setRange(-999999.99, 999999.99)
        self.spin_saldo.setDecimals(2)
        self.spin_saldo.setSingleStep(1.0)
        self.spin_saldo.setValue(valor_defecto)
        form.addRow("Saldo inicial (€):", self.spin_saldo)
        layout.addLayout(form)

        botones = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel,
            parent=self,
        )
        botones.accepted.connect(self.accept)
        botones.rejected.connect(self.reject)
        layout.addWidget(botones)

    def saldo(self) -> float:
        return float(self.spin_saldo.value())


class LimpiezaWorker(QObject):
    log = Signal(str, str)  # (nivel, mensaje)
    terminado = Signal()
    error = Signal(str)

    def __init__(self, conn, saldo_inicial: float):
        super().__init__()
        self.conn = conn
        self.saldo_inicial = saldo_inicial

    def run(self) -> None:
        try:
            ejecutar_limpieza(self.conn, self.saldo_inicial, log_cb=self.log.emit)
            self.terminado.emit()
        except Exception as e:
            self.error.emit(str(e))


class PanelMantenimientoBD(QWidget):
    def __init__(self, conn, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.conn = conn
        self._thread: Optional[QThread] = None
        self._worker: Optional[LimpiezaWorker] = None

        layout = QVBoxLayout(self)

        self.btn_limpiar = QPushButton("Limpiar y reinicializar BD")
        self.btn_limpiar.clicked.connect(self._iniciar_limpieza)
        layout.addWidget(self.btn_limpiar)

        self.txt_log = QPlainTextEdit()
        self.txt_log.setReadOnly(True)
        layout.addWidget(self.txt_log)

    def _agregar_log(self, nivel: str, mensaje: str) -> None:
        prefijos = {
            "ok": "✔",
            "warn": "⚠",
            "error": "❌",
            "info": "ℹ",
        }
        prefijo = prefijos.get(nivel, "•")
        self.txt_log.appendPlainText(f"{prefijo} {mensaje}")

    def _iniciar_limpieza(self) -> None:
        confirmacion = QMessageBox.question(
            self,
            "Confirmar reinicialización",
            "Se eliminarán los datos de las tablas configuradas y se reiniciarán las secuencias. ¿Continuar?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if confirmacion != QMessageBox.Yes:
            return

        dialogo = DialogoSaldoInicial(self)
        if dialogo.exec() != QDialog.Accepted:
            return

        saldo_inicial = dialogo.saldo()
        self.txt_log.clear()
        self.btn_limpiar.setEnabled(False)

        self._thread = QThread(self)
        self._worker = LimpiezaWorker(self.conn, saldo_inicial)
        self._worker.moveToThread(self._thread)

        self._thread.started.connect(self._worker.run)
        self._worker.log.connect(self._agregar_log)
        self._worker.terminado.connect(self._on_terminado)
        self._worker.error.connect(self._on_error)

        self._worker.terminado.connect(self._thread.quit)
        self._worker.error.connect(self._thread.quit)
        self._thread.finished.connect(self._worker.deleteLater)
        self._thread.finished.connect(self._thread.deleteLater)

        self._thread.start()

    def _on_terminado(self) -> None:
        self.btn_limpiar.setEnabled(True)
        QMessageBox.information(
            self,
            "Listo",
            "La base de datos se ha reinicializado correctamente.",
        )

    def _on_error(self, detalle: str) -> None:
        self.btn_limpiar.setEnabled(True)
        QMessageBox.critical(self, "Error", f"Falló la limpieza:\n{detalle}")
