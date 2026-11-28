BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "companias" (
	"cod_compania"	INTEGER,
	"nombre"	TEXT NOT NULL UNIQUE,
	PRIMARY KEY("cod_compania")
);
CREATE TABLE IF NOT EXISTS "contratos_energia" (
	"id_contrato"	INTEGER,
	"ppunta"	REAL NOT NULL,
	"pv_ppunta"	REAL NOT NULL,
	"pvalle"	REAL NOT NULL,
	"pv_pvalle"	REAL NOT NULL,
	"pv_conpunta"	REAL NOT NULL,
	"pv_conllano"	REAL NOT NULL,
	"pv_convalle"	REAL NOT NULL,
	"vertido"	INTEGER NOT NULL,
	"pv_excedent"	REAL NOT NULL,
	PRIMARY KEY("id_contrato"),
	FOREIGN KEY("id_contrato") REFERENCES "contratos_identificacion"("id_contrato")
);
CREATE TABLE IF NOT EXISTS "contratos_energia_test" (
	"id_contrato"	INTEGER,
	"ppunta"	REAL NOT NULL,
	"pv_ppunta"	REAL NOT NULL,
	"pvalle"	REAL NOT NULL,
	"pv_pvalle"	REAL NOT NULL,
	"pv_conpunta"	REAL NOT NULL,
	"pv_conllano"	REAL NOT NULL,
	"pv_convalle"	REAL NOT NULL,
	"vertido"	INTEGER NOT NULL,
	"pv_excedent"	REAL NOT NULL,
	PRIMARY KEY("id_contrato"),
	FOREIGN KEY("id_contrato") REFERENCES "contratos_identificacion_test"("id_contrato")
);
CREATE TABLE IF NOT EXISTS "contratos_gastos" (
	"id_contrato"	INTEGER,
	"bono_social"	REAL NOT NULL,
	"alq_contador"	REAL NOT NULL,
	"otros_gastos"	REAL NOT NULL,
	"i_electrico"	REAL NOT NULL,
	"iva"	REAL NOT NULL,
	PRIMARY KEY("id_contrato"),
	FOREIGN KEY("id_contrato") REFERENCES "contratos_identificacion"("id_contrato")
);
CREATE TABLE IF NOT EXISTS "contratos_gastos_test" (
	"id_contrato"	INTEGER,
	"bono_social"	REAL NOT NULL,
	"alq_contador"	REAL NOT NULL,
	"otros_gastos"	REAL NOT NULL,
	"i_electrico"	REAL NOT NULL,
	"iva"	REAL NOT NULL,
	PRIMARY KEY("id_contrato"),
	FOREIGN KEY("id_contrato") REFERENCES "contratos_identificacion_test"("id_contrato")
);
CREATE TABLE IF NOT EXISTS "contratos_identificacion" (
	"id_contrato"	INTEGER,
	"ncontrato"	TEXT NOT NULL,
	"suplemento"	INTEGER NOT NULL,
	"compania"	TEXT NOT NULL,
	"codigo_postal"	TEXT NOT NULL,
	"fec_inicio"	TEXT NOT NULL,
	"fec_final"	TEXT NOT NULL,
	"efec_suple"	TEXT NOT NULL,
	"fin_suple"	TEXT NOT NULL,
	"fec_anulacion"	TEXT,
	PRIMARY KEY("id_contrato" AUTOINCREMENT),
	FOREIGN KEY("codigo_postal") REFERENCES "cpostales"("codigo_postal")
);
CREATE TABLE IF NOT EXISTS "contratos_identificacion_test" (
	"id_contrato"	INTEGER,
	"ncontrato"	TEXT NOT NULL,
	"suplemento"	INTEGER NOT NULL,
	"compania"	TEXT NOT NULL,
	"codigo_postal"	TEXT NOT NULL,
	"fec_inicio"	TEXT NOT NULL,
	"fec_final"	TEXT NOT NULL,
	"efec_suple"	TEXT NOT NULL,
	"fin_suple"	TEXT NOT NULL,
	"fec_anulacion"	TEXT,
	PRIMARY KEY("id_contrato" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "cpostales" (
	"codigo_postal"	,
	"poblacion"	,
	PRIMARY KEY("codigo_postal")
);
CREATE TABLE IF NOT EXISTS "estadisticas_mensuales" (
	"id"	INTEGER,
	"fecha_inicio"	TEXT NOT NULL,
	"fecha_fin"	TEXT NOT NULL,
	"produccion"	REAL NOT NULL,
	"consumo"	REAL NOT NULL,
	"excedentes"	REAL NOT NULL,
	"comprado"	REAL NOT NULL,
	"fuente"	TEXT DEFAULT 'manual',
	PRIMARY KEY("id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "factura_calculos" (
	"id_calculo"	INTEGER,
	"nfactura"	TEXT NOT NULL,
	"fecha_calculo"	TEXT NOT NULL,
	"version_motor"	TEXT NOT NULL,
	"total_energia"	REAL NOT NULL,
	"total_cargos"	REAL NOT NULL,
	"total_servicios"	REAL NOT NULL,
	"total_iva"	REAL NOT NULL,
	"cloud_aplicado"	REAL NOT NULL,
	"cloud_sobrante"	REAL NOT NULL,
	"total_final"	REAL NOT NULL,
	"detalles_json"	TEXT NOT NULL,
	"bono_social"	REAL,
	"alq_contador"	REAL,
	"otros_gastos"	REAL,
	"i_electrico"	REAL,
	"iva"	REAL,
	PRIMARY KEY("id_calculo" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "factura_calculos_test" (
	"id_calculo"	INTEGER,
	"nfactura"	TEXT NOT NULL,
	"fecha_calculo"	TEXT NOT NULL,
	"version_motor"	TEXT NOT NULL,
	"total_energia"	REAL NOT NULL,
	"total_cargos"	REAL NOT NULL,
	"total_servicios"	REAL NOT NULL,
	"total_iva"	REAL NOT NULL,
	"cloud_aplicado"	REAL NOT NULL,
	"cloud_sobrante"	REAL NOT NULL,
	"total_final"	REAL NOT NULL,
	"detalles_json"	TEXT NOT NULL,
	"bono_social"	REAL,
	"alq_contador"	REAL,
	"otros_gastos"	REAL,
	"i_electrico"	REAL,
	"iva"	REAL,
	PRIMARY KEY("id_calculo" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "facturas" (
	"nfactura"	TEXT,
	"inicio_factura"	TEXT NOT NULL,
	"fin_factura"	TEXT NOT NULL,
	"dias_factura"	INTEGER NOT NULL,
	"fec_emision"	TEXT NOT NULL,
	"consumo_punta"	REAL,
	"consumo_llano"	REAL,
	"consumo_valle"	REAL,
	"excedentes"	REAL,
	"importe_compensado"	REAL,
	"servicios"	REAL,
	"dcto_servicios"	REAL,
	"saldos_pendientes"	REAL,
	"bat_virtual"	REAL,
	"recalcular"	INTEGER DEFAULT 0,
	"estado"	TEXT DEFAULT 'Emitida',
	"rectifica_a"	TEXT,
	"ncontrato"	TEXT,
	"suplemento"	INTEGER,
	PRIMARY KEY("nfactura")
);
CREATE TABLE IF NOT EXISTS "facturas_test" (
	"nfactura"	TEXT,
	"inicio_factura"	TEXT NOT NULL,
	"fin_factura"	TEXT NOT NULL,
	"dias_factura"	INTEGER NOT NULL,
	"fec_emision"	TEXT NOT NULL,
	"consumo_punta"	REAL,
	"consumo_llano"	REAL,
	"consumo_valle"	REAL,
	"excedentes"	REAL,
	"importe_compensado"	REAL,
	"servicios"	REAL,
	"dcto_servicios"	REAL,
	"saldos_pendientes"	REAL,
	"bat_virtual"	REAL,
	"recalcular"	INTEGER DEFAULT 0,
	"estado"	TEXT DEFAULT 'Emitida',
	"rectifica_a"	TEXT,
	"ncontrato"	TEXT,
	"suplemento"	INTEGER,
	PRIMARY KEY("nfactura")
);
CREATE TABLE IF NOT EXISTS "saldo_cloud" (
	"ncontrato"	INTEGER,
	"saldo"	REAL NOT NULL,
	PRIMARY KEY("ncontrato")
);
CREATE TABLE IF NOT EXISTS "saldo_cloud_inicial_test" (
	"id"	INTEGER,
	"saldo_inicial"	REAL NOT NULL,
	"fecha"	TEXT NOT NULL,
	PRIMARY KEY("id")
);
CREATE TABLE IF NOT EXISTS "saldo_cloud_test" (
	"ncontrato"	TEST,
	"saldo"	REAL NOT NULL,
	PRIMARY KEY("ncontrato")
);
CREATE TABLE IF NOT EXISTS "version_motor" (
	"version"	TEXT,
	"fecha_inicio"	TEXT NOT NULL,
	"fecha_fin"	TEXT,
	PRIMARY KEY("version")
);
CREATE TABLE IF NOT EXISTS "version_motor_test" (
	"version"	TEXT,
	"fecha_inicio"	TEXT NOT NULL,
	"fecha_fin"	TEXT,
	PRIMARY KEY("version")
);
CREATE VIEW v_consumos as SELECT ncontrato, strftime('%m-%Y', inicio_factura) AS mes_año,
consumo_punta AS Punta, consumo_llano AS Llano, consumo_valle AS Valle,
excedentes AS Excedentes
FROM facturas;
CREATE VIEW v_datos_calculo AS
    SELECT
        -- Factura
        fa.ncontrato,
        fa.suplemento,
        fa.nfactura,
        fa.inicio_factura,
        fa.fin_factura,
        fa.dias_factura,
        fa.consumo_punta,
        fa.consumo_llano,
        fa.consumo_valle,
        fa.excedentes,
        fa.servicios,
        fa.dcto_servicios,
        fa.saldos_pendientes,
        fa.bat_virtual,

        -- Suplemento correcto
        ci.id_contrato,
        ci.efec_suple,
        ci.fin_suple,

        -- Contratos energía
        ce.ppunta,
        ce.pv_ppunta,
        ce.pvalle,
        ce.pv_pvalle,
        ce.pv_conpunta,
        ce.pv_conllano,
        ce.pv_convalle,
        ce.pv_excedent,

        -- Contratos gastos
        cg.bono_social,
        cg.alq_contador,
        cg.otros_gastos,
        cg.i_electrico,
        cg.iva

    FROM facturas fa
    JOIN contratos_identificacion ci
        ON ci.ncontrato = fa.ncontrato
       AND fa.inicio_factura BETWEEN ci.efec_suple AND ci.fin_suple
    JOIN contratos_energia ce
        ON ce.id_contrato = ci.id_contrato
    JOIN contratos_gastos cg
        ON cg.id_contrato = ci.id_contrato;
CREATE VIEW v_datos_calculo_test AS
        SELECT
            fa.ncontrato,
            fa.suplemento,
            fa.nfactura,
            fa.inicio_factura,
            fa.fin_factura,
            fa.dias_factura,
            fa.consumo_punta,
            fa.consumo_llano,
            fa.consumo_valle,
            fa.excedentes,
            fa.servicios,
            fa.dcto_servicios,
            fa.saldos_pendientes,
            fa.bat_virtual,
            ci.id_contrato,
            ci.efec_suple,
            ci.fin_suple,
            ce.ppunta,
            ce.pv_ppunta,
            ce.pvalle,
            ce.pv_pvalle,
            ce.pv_conpunta,
            ce.pv_conllano,
            ce.pv_convalle,
            ce.pv_excedent,
            cg.bono_social,
            cg.alq_contador,
            cg.otros_gastos,
            cg.i_electrico,
            cg.iva
        FROM facturas_test fa
        JOIN contratos_identificacion_test ci
            ON ci.ncontrato = fa.ncontrato
           AND fa.inicio_factura BETWEEN ci.efec_suple AND ci.fin_suple
        JOIN contratos_energia_test ce
            ON ce.id_contrato = ci.id_contrato
        JOIN contratos_gastos_test cg
            ON cg.id_contrato = ci.id_contrato;
CREATE VIEW vista_contratos AS
        SELECT
            ci.id_contrato, ci.ncontrato, ci.suplemento,
            ci.compania, ci.codigo_postal,
            cp.poblacion, ci.fec_inicio, ci.fec_final,
            ci.efec_suple, ci.fin_suple, ci.fec_anulacion,
            ce.ppunta, ce.pv_ppunta, ce.pvalle, ce.pv_pvalle,
            ce.pv_conpunta, ce.pv_conllano, ce.pv_convalle,
            ce.vertido, ce.pv_excedent, cg.bono_social,
            cg.alq_contador, cg.otros_gastos, cg.i_electrico, cg.iva
            FROM contratos_identificacion ci
            JOIN contratos_energia ce ON ci.id_contrato = ce.id_contrato
            JOIN contratos_gastos cg ON ci.id_contrato = cg.id_contrato
            JOIN cpostales cp ON ci.codigo_postal = cp.codigo_postal;
CREATE VIEW vista_contratos_facturacion AS
    SELECT
        c.id_contrato,
        c.ncontrato,
        c.compania,
        c.codigo_postal,
        cp.poblacion
    FROM contratos_identificacion c
    LEFT JOIN cpostales cp
        ON c.codigo_postal = cp.codigo_postal;
CREATE UNIQUE INDEX IF NOT EXISTS "cod_compania" ON "companias" (
	"cod_compania"	ASC
);
CREATE UNIQUE INDEX IF NOT EXISTS "cpostal" ON "companias" (
	"cod_compania"
);
CREATE INDEX IF NOT EXISTS "idx_facturas_fec_emision" ON "facturas" (
	"fec_emision"
);
COMMIT;
