-- ==============================================================================
-- SOLVEX - Scripts de inserción de datos para tablas maestras
-- Ejecutar DESPUÉS de correr: python manage.py migrate
-- Base de datos: MySQL / MariaDB
-- ==============================================================================


-- ==============================================================================
-- 1. TIPOS DE SOPORTE
-- ==============================================================================
-- Debe coincidir con el campo 'categoria' del modelo Usuario
-- para que el filtro del dashboard del admin funcione correctamente.
-- ==============================================================================
INSERT INTO tickets_tiposoporte (nombre,activo) VALUES
('Soporte Técnico', 1),
('Soporte Operativo', 1),
('Área de Desarrollo', 1);


-- ==============================================================================
-- 2. AGENCIAS Y CORRESPONSALES
-- ==============================================================================
INSERT INTO tickets_agenciacorresponsal (nombre, activo) VALUES
('No Aplica', 1),
('Agencia Principal', 1),
('Agencia Granada', 1),
('Agencia Popular', 1),
('Agencia Catama', 1),
('Agencia Porfía', 1),
('Agencia Montecarlo', 1),
('Agencia Acacías', 1),
('Agencia Vistahermosa', 1),
('Agencia Guayabetal', 1),
('Agencia Barranca de Upía', 1),
('Agencia Cabuyaro', 1),
('Agencia Puerto Gaitán', 1),
('Corresponsal Puerto López', 1),
('Corresponsal El Castillo', 1),
('Corresponsal Lejanías', 1),
('Corresponsal Puerto Lleras', 1),
('Corresponsal Puerto Rico', 1),
('Corresponsal Cumaral', 1),
('Corresponsal Mesetas', 1),
('Corresponsal Uribe', 1),
('Corresponsal Yopal', 1),
('Corresponsal Villanueva', 1);


-- ==============================================================================
-- 3. ÁREAS ADMINISTRATIVAS
-- ==============================================================================
INSERT INTO tickets_areaadministrativa (nombre, activo) VALUES
('No Aplica', 1),
('Gerencia General', 1),
('Gerencia Innovación y Transformación', 1),
('Gerencia Comercial', 1),
('Oficial de Cumplimiento', 1),
('Oficial de Riesgo', 1),
('Servicios Administrativos', 1),
('Talento Humano', 1),
('Operaciones', 1),
('Contabilidad', 1),
('Revisoría', 1),
('Auditoria', 1),
('Credito', 1),
('Cartera', 1),
('Cobranza', 1),
('Garantías', 1),
('Comunicaciones', 1),
('Convenios', 1),
('Canales', 1);


-- ==============================================================================
-- 4. MOTIVOS DE CIERRE
-- ==============================================================================
INSERT INTO tickets_motivocierre (codigo, nombre, activo) VALUES
('resuelto', 'Resuelto', 1),
('error_aplicativo', 'Error de aplicativo', 1),
('error_usuario', 'Error de usuario', 1),
('falta_capacitacion', 'Falta de capacitación', 1),
('duplicado', 'Ticket duplicado', 1),
('no_corresponde', 'No corresponde a esta área', 1);


-- ==============================================================================
-- 5. ESTADOS DE TICKET
-- ==============================================================================
INSERT INTO tickets_ticket_estado (id_estado, nombre) VALUES
('abierto', 'Abierto'),
('en_progreso', 'En Progreso'),
('cerrado', 'Cerrado');


-- ==============================================================================
-- 6. PRIORIDADES DE TICKET
-- ==============================================================================
INSERT INTO tickets_ticket_prioridad (id_prioridad, nombre) VALUES
('alta', 'Alta'),
('media', 'Media'),
('baja', 'Baja');



-- ==============================================================================
-- 7. Usuarios de CSV
-- ==============================================================================
INSERT INTO usuario_usuario
  (password, last_login, is_superuser, username, first_name, last_name,
   is_staff, is_active, date_joined, id_usuario, nombre, cargo,
   area_agencia, email, debe_cambiar_contrasena, categoria, rol)
VALUES
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'maria.bermudez', '', '', 0, 1, NOW(), 1121848138, 'BERMUDEZ JAIMES MARIA ANGELICA', 'COORDINADOR DE GARANTIAS', 'ADMINISTRATIVA', 'coordinador.garantias@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'claudia.velandia', '', '', 0, 1, NOW(), 52330215, 'VELANDIA CUERVO CLAUDIA SAY', 'ASESOR OPERATIVO', 'VISTAHERMOSA', 'subdirector.vistahermosa@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'eva.molina', '', '', 0, 1, NOW(), 1121959290, 'MOLINA DURAN EVA MELISSA', 'SUPERNUMERARIO', 'CABUYARO', 'cajero-01.cabuyaro@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'ana.duarte', '', '', 0, 1, NOW(), 40328201, 'DUARTE GUIZA ANA BERTILDE', 'CAJERO', 'MONTECARLO', 'cajero-01.montecarlo@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'william.neira', '', '', 0, 1, NOW(), 86061877, 'NEIRA GOMEZ WILLIAM FERNEY', 'CAJERO', 'PRINCIPAL', 'cajero-02.principal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'duan.clavijo', '', '', 0, 1, NOW(), 1121847267, 'CLAVIJO QUEVEDO DUAN ALEXIS', 'CAJERO', 'PORFIA', 'cajero-01.porfia@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'yesenia.zamora', '', '', 0, 1, NOW(), 1113038249, 'ZAMORA QUINTERO YESENIA', 'DIRECTOR DE AGENCIA', 'CATAMA', 'director.catama@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'diesmy.correa', '', '', 0, 1, NOW(), 40362555, 'CORREA LEGUIZAMON DIESMY LILIANA', 'DIRECTOR DE AGENCIA', 'GRANADA', 'director.granada@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'cristhian.rodriguez', '', '', 0, 1, NOW(), 1121871964, 'RODRIGUEZ GUERRERO CRISTHIAN MAURICIO', 'DIRECTOR DE AGENCIA', 'PORFIA', 'director.porfia@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'carlos.molina', '', '', 0, 1, NOW(), 17344545, 'MOLINA LOPEZ CARLOS ALBERTO', 'DIRECTOR DE AGENCIA', 'POPULAR', 'director.popular@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'inelda.velasquez', '', '', 0, 1, NOW(), 20855586, 'VELASQUEZ CRUZ INELDA MARIA', 'DIRECTOR DE AGENCIA', 'GUAYABETAL', 'director.guayabetal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'alba.santofimio', '', '', 0, 1, NOW(), 30518145, 'SANTOFIMIO GOMEZ ALBA NELLY', 'DIRECTOR DE AGENCIA', 'BARRANCA DE UPIA', 'director.barranca@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'monica.gallo', '', '', 0, 1, NOW(), 53159518, 'GALLO QUINTERO MONICA ALEXANDRA', 'DIRECTOR DE AGENCIA', 'PRINCIPAL', 'director.principal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'yinssy.godoy', '', '', 0, 1, NOW(), 40306372, 'GODOY TOLOZA YINSSY LISETDI', 'ASESOR OPERATIVO', 'GRANADA', 'subdirector.granada@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'hector.trujillo', '', '', 0, 1, NOW(), 1003649580, 'TRUJILLO GARCIA HECTOR FERNANDO', 'ASESOR MICROFINANZAS', 'GUAYABETAL', 'ase.externo-01.guayabetal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'angie.moreno', '', '', 0, 1, NOW(), 1121965866, 'MORENO FERNANDEZ ANGIE VALENTINA', 'CAJERO', 'CATAMA', 'cajero-01.catama@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'karen.amaya', '', '', 0, 1, NOW(), 1121886603, 'AMAYA NAVARRO KAREN JULIETH', 'GESTOR DE COBRANZA', 'ADMINISTRATIVA', 'gestor.cobro-01@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'alberto.lopez', '', '', 0, 1, NOW(), 1118549260, 'LOPEZ CARLOS ALBERTO', 'ASESOR MICROFINANZAS', 'YOPAL', 'ase.externo-01.yopal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'cristian.matoma', '', '', 0, 1, NOW(), 1006771855, 'MATOMA BUSTAMANTE CRISTIAN CAMILO', 'ASESOR MICROFINANZAS', 'POPULAR', 'ase.externo-01.popular@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'linda.rodriguez', '', '', 0, 1, NOW(), 1006093280, 'RODRIGUEZ LOAIZA LINDA JULIETH', 'ASESOR MICROFINANZAS', 'PUERTO LLERAS', 'ase.externo-01.puertolleras@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'jehison.pedroza', '', '', 0, 1, NOW(), 1120356290, 'PEDROZA BARRAGAN JEHISON FERNEY', 'ASESOR MICROFINANZAS', 'LEJANIAS', 'ase.externo-01.lejanias@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'ingrid.restrepo', '', '', 0, 1, NOW(), 1049608346, 'RESTREPO QUINTANA INGRID NATALIA', 'ASESOR MICROFINANZAS', 'CATAMA', 'ase.externo-01.catama@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'karin.ovalle', '', '', 0, 1, NOW(), 1121908022, 'OVALLE BASTIDAS KARIN ALEJANDRA', 'ASESOR MICROFINANZAS', 'PRINCIPAL', 'ase.externo-02.principal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'jafet.mora', '', '', 0, 1, NOW(), 1026281576, 'MORA LOPEZ JAFET ANDRES', 'ANALISTA INFRAESTRUCTURA T.I', 'ADMINISTRATIVA', 'analista.infraestructura-ti@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'tulia.rodriguez', '', '', 0, 1, NOW(), 40402105, 'RODRIGUEZ IRIARTE TULIA AMPARO', 'LIDER DE RELACIONES Y COMUNICACIONES', 'ADMINISTRATIVA', 'lider.comunicaciones@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'dania.rondon', '', '', 0, 1, NOW(), 1121951391, 'RONDON ALMARIO DANIA YULISA', 'AUXILIAR GESTION DOCUMENTAL', 'POPULAR', 'aux.gest.documental-04@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'carmen.campos', '', '', 0, 1, NOW(), 40215461, 'CAMPOS BONILLA CARMEN YAMILE', 'ANALISTA DE CREDITO', 'ADMINISTRATIVA', 'analista.credito-04@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'cristihan.carrillo', '', '', 0, 1, NOW(), 1006825692, 'CARRILLO BARRERA CRISTIHAN CAMILO', 'ANALISTA DE FORMACION Y DESARROLLO', 'ADMINISTRATIVA', 'analista.formacion-desarrollo@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'angie.rubiano', '', '', 0, 1, NOW(), 1012354059, 'RUBIANO GARZON ANGIE NHATALY', 'CAJERO', 'ACACIAS', 'cajero-01.acacias@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'maricela.lotero', '', '', 0, 1, NOW(), 65813565, 'LOTERO BETANCOURTH MARICELA', 'ASESOR COMERCIAL', 'MESETAS', 'ase.comercial-01.mesetas@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'giovanny.palacios', '', '', 0, 1, NOW(), 86080032, 'PALACIOS CUARTAS GIOVANNY ANDRES', 'DIRECTOR DE INGENIERIA T.I', 'ADMINISTRATIVA', 'director.ti@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'yuly.amaya', '', '', 0, 1, NOW(), 1121898218, 'AMAYA BURGOS YULY PAOLA', 'ANALISTA OPERATIVO CONVENIOS', 'ADMINISTRATIVA', 'convenios@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'steven.castillo', '', '', 0, 1, NOW(), 1121895832, 'CASTILLO PEREZ STEVEN', 'COORDINADOR GESTION DOCUMENTAL', 'ADMINISTRATIVA', 'coord.gestion.documental@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'patricia.veloza', '', '', 0, 1, NOW(), 1121816877, 'VELOZA ADRIANA PATRICIA', 'ANALISTA DE SERVICIO AL ASOCIADO', 'ADMINISTRATIVA', 'servicioalasociado@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'kevin.ruiz', '', '', 0, 1, NOW(), 1006797855, 'RUIZ VALERO KEVIN ESTEBAN', 'ANALISTA OPERATIVO DE PROCESOS', 'ADMINISTRATIVA', 'analista.procesos@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'maria.rodriguez', '', '', 0, 1, NOW(), 40390032, 'RODRIGUEZ HERRERA MARIA EUGENIA', 'AUXILIAR GESTION DOCUMENTAL', 'POPULAR', 'aux.gest.documental-03@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'andrea.ramirez', '', '', 0, 1, NOW(), 1121839609, 'RAMIREZ QUILCUE ANDREA BIBIANA', 'AUXILIAR GESTION DOCUMENTAL', 'POPULAR', 'aux.gest.documental-02@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'samir.barragan', '', '', 0, 1, NOW(), 1120870426, 'BARRAGAN RAMIREZ SAMIR YESID', 'ASESOR MICROFINANZAS', 'PUERTO LOPEZ', 'ase.externo-01.puertolopez@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'blanca.henao', '', '', 0, 1, NOW(), 40449584, 'HENAO MARIN BLANCA DEYSI', 'ASESOR MICROFINANZAS', 'GRANADA', 'ase.externo-01.granada@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'yulith.silva', '', '', 0, 1, NOW(), 1121835334, 'SILVA PAEZ YULITH ANDREA', 'ASESOR OPERATIVO', 'MONTECARLO', 'subdirector.montecarlo@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'brenda.gordillo', '', '', 0, 1, NOW(), 1121911450, 'GORDILLO REYES BRENDA DAMARIS', 'ASESOR OPERATIVO', 'CATAMA', 'subdirector.catama@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'luz.pulido', '', '', 0, 1, NOW(), 40188354, 'PULIDO NARANJO LUZ MARY', 'ASESOR OPERATIVO', 'PORFIA', 'subdirector.porfia@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'luz.gonzalez', '', '', 0, 1, NOW(), 1121828140, 'GONZALEZ TORRES LUZ HELENA', 'ASISTENTE DE GERENCIA', 'ADMINISTRATIVA', 'asistente.gerencia@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'leydi.riveros', '', '', 0, 1, NOW(), 1121840544, 'RIVEROS VANEGAS LEYDI ROCIO', 'ASESOR OPERATIVO', 'PRINCIPAL', 'subdirector.principal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'consuelo.prieto', '', '', 0, 1, NOW(), 40391191, 'PRIETO LINARES CONSUELO', 'ASESOR OPERATIVO', 'ADMINISTRATIVA', 'aprendiz.comercial@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'ingrid.rodriguez', '', '', 0, 1, NOW(), 1121940937, 'RODRIGUEZ CONTRERAS INGRID TATIANA', 'AUXILIAR DE CREDITO', 'ADMINISTRATIVA', 'auxiliar.credito-01@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'rocio.avellaneda', '', '', 0, 1, NOW(), 40437210, 'AVELLANEDA RINCON ROCIO DEL PILAR', 'GERENTE GENERAL', 'ADMINISTRATIVA', 'gerente.general@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'jeimy.ruiz', '', '', 0, 1, NOW(), 1119894379, 'RUIZ TORRES JEIMY JOHANNA', 'APRENDIZ SENA ETAPA PRUDUCTIVA', 'ADMINISTRATIVA', 'aprendiz.contable@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'jency.luna', '', '', 0, 1, NOW(), 1123802520, 'LUNA MANRIQUE JENCY DAYANA', 'APRENDIZ SENA ETAPA PRUDUCTIVA', 'ADMINISTRATIVA', 'pendiente@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'yanyra.trujillo', '', '', 0, 1, NOW(), 40441780, 'TRUJILLO PARDO YANYRA LISETH', 'CAJERO', 'GUAYABETAL', 'cajero-01.guayabetal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'duban.lozano', '', '', 0, 1, NOW(), 1121948786, 'LOZANO MOJICA DUBAN FELIPE', 'ANALISTA CONTABLE', 'ADMINISTRATIVA', 'analista.contable-02@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'heidy.angarita', '', '', 0, 1, NOW(), 1121834339, 'ANGARITA ACOSTA HEIDY VALENTINA', 'RECEPCIONISTA', 'ADMINISTRATIVA', 'correspondencia@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'nidia.rodas', '', '', 0, 1, NOW(), 40329934, 'RODAS PEREZ NIDIA', 'ANALISTA DE CREDITO', 'ADMINISTRATIVA', 'analista.credito-03@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'lizeth.lombo', '', '', 0, 1, NOW(), 1121878449, 'LOMBO ACHURY LIZETH MARCELA', 'DIRECTOR FINANCIERO', 'ADMINISTRATIVA', 'contador@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'aydee.ruiz', '', '', 0, 1, NOW(), 1121877546, 'RUIZ MALDONADO AYDEE ALEJANDRA', 'DIRECTOR DE AGENCIA', 'CABUYARO', 'director.cabuyaro@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'jorge.gaitan', '', '', 0, 1, NOW(), 1121829117, 'GAITAN BOHORQUEZ JORGE ANDRES', 'LIDER TALENTO HUMANO', 'ADMINISTRATIVA', 'lider.talento-humano@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'yeny.gonzalez', '', '', 0, 1, NOW(), 39670518, 'GONZALEZ VELANDIA YENY', 'ANALISTA DE DESEMBOLSOS', 'ADMINISTRATIVA', 'analista.desembolsos@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'maryury.santos', '', '', 0, 1, NOW(), 1121922848, 'SANTOS BERNAL MARYURY VANESSA DEL PILAR', 'ANALISTA DE CONTROL TRANSACCIONAL', 'ADMINISTRATIVA', 'analista.controltransaccional@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'derli.torres', '', '', 0, 1, NOW(), 1121944353, 'TORRES ARAGON DERLI JOHANA', 'AUXILIAR DE CREDITO', 'ADMINISTRATIVA', 'auxiliar.credito-04@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'luz.mendoza', '', '', 0, 1, NOW(), 40266402, 'MENDOZA RAMIREZ LUZ ARGENIS', 'ASESOR MICROFINANZAS', 'PUERTO RICO', 'ase.externo-01.puertorico@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'maria.amador', '', '', 0, 1, NOW(), 39951195, 'AMADOR VARGAS MARIA ALEXANDRA', 'ASESOR COMERCIAL', 'VILLANUEVA', 'ase.comercial-01.villanueva@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'edgar.rondon', '', '', 0, 1, NOW(), 1120866551, 'RONDON ACERO EDGAR ALEXANDER', 'ASESOR COMERCIAL', 'PUERTO LOPEZ', 'ase.comercial-01.puertolopez@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'yina.ariza', '', '', 0, 1, NOW(), 1119888807, 'ARIZA GARCIA YINA PAOLA', 'ASESOR COMERCIAL', 'CUMARAL', 'ase.comercial-01.cumaral@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'pablo.aranguren', '', '', 0, 1, NOW(), 86048885, 'ARANGUREN VALENCIA PABLO ENRIQUE', 'LIDER INFRAESTRUCTURA T.I', 'ADMINISTRATIVA', 'adm.db@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'vivi.manrique', '', '', 0, 1, NOW(), 1121905644, 'MANRIQUE DIAZ VIVI JOHANA', 'ASESOR MICROFINANZAS', 'URIBE', 'ase.externo-02.uribe@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'diana.yela', '', '', 0, 1, NOW(), 1075226030, 'YELA ARTEAGA DIANA PATRICIA', 'ASESOR MICROFINANZAS', 'ACACIAS', 'ase.externo-02.acacias@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'wilman.torres', '', '', 0, 1, NOW(), 11685423, 'TORRES CRUZ WILMAN', 'ASESOR MICROFINANZAS', 'VISTAHERMOSA', 'ase.externo-02.vistahermosa@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'ray.hernandez', '', '', 0, 1, NOW(), 1121877674, 'HERNANDEZ DAZA RAY ESNEIDER', 'ASESOR MICROFINANZAS', 'CABUYARO', 'ase.externo-01.cabuyaro@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'indira.morales', '', '', 0, 1, NOW(), 1121877385, 'MORALES CESPEDES INDIRA NATALIA', 'ASESOR MICROFINANZAS', 'EL CASTILLO', 'ase.comercial-01.castillo@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'yurely.garcia', '', '', 0, 1, NOW(), 1119890562, 'GARCIA OLIVEROS YURELY MABITH', 'ASESOR MICROFINANZAS', 'CUMARAL', 'ase.externo-01.cumaral@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'laura.sorza', '', '', 0, 1, NOW(), 1123059440, 'SORZA ANGARITA LAURA LUCIA', 'ASESOR COMERCIAL', 'EL CASTILLO', 'ase.externo-01.castillo@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'lucy.ladino', '', '', 0, 1, NOW(), 40432359, 'LADINO ROMERO LUCY HONEYDA', 'ASESOR COMERCIAL', 'PRINCIPAL', 'ase.comercial-03.principal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'maria.hernandez', '', '', 0, 1, NOW(), 1121958618, 'HERNANDEZ CALDERON MARIA FERNANDA', 'ASESOR COMERCIAL', 'POPULAR', 'ase.comercial-01.popular@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'diana.cartagena', '', '', 0, 1, NOW(), 1105685368, 'CARTAGENA JIMENEZ DIANA MARCELA', 'ASESOR COMERCIAL', 'LEJANIAS', 'ase.comercial-01.lejanias@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'angie.espinosa', '', '', 0, 1, NOW(), 1123430700, 'ESPINOSA GALLEGO ANGIE CAROLINA', 'ASESOR COMERCIAL', 'PUERTO LLERAS', 'ase.comercial-01.puertolleras@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'angie.ramirez', '', '', 0, 1, NOW(), 1192773369, 'RAMIREZ CORDERO ANGIE PAOLA', 'ASESOR COMERCIAL', 'PRINCIPAL', 'ase.comercial-02.principal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'gina.calderon', '', '', 0, 1, NOW(), 40341131, 'CALDERON SUAREZ GINA ALESSANDRA', 'ASESOR COMERCIAL', 'PRINCIPAL', 'ase.comercial-01.principal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'sandra.troncoso', '', '', 0, 1, NOW(), 52040269, 'TRONCOSO CARRILLO SANDRA PATRICIA', 'ASISTENTE ADMINISTRATIVO', 'ADMINISTRATIVA', 'consejo.administracion@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'adriana.castillo', '', '', 0, 1, NOW(), 41213958, 'CASTILLO YASMID ADRIANA', 'ASESOR COMERCIAL', 'ADMINISTRATIVA', 'aprendiz.comercial-02@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'darly.chavez', '', '', 0, 1, NOW(), 1121880890, 'CHAVEZ ALVAREZ DARLY YISMENCY', 'LIDER DE OPERACIONES', 'ADMINISTRATIVA', 'lider.operaciones@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'andres.jimenez', '', '', 0, 1, NOW(), 1075309000, 'JIMENEZ GARCIA ANDRES FERNANDO', 'ANALISTA DE INGENIERIA ORGANIZACIONAL', 'ADMINISTRATIVA', 'lider.desarrollo-transformacion@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'sandra.gomez', '', '', 0, 1, NOW(), 35263886, 'GOMEZ RODRIGUEZ SANDRA MILENA', 'ASESOR COMERCIAL', 'MONTECARLO', 'ase.comercial-01.montecarlo@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'esmeralda.olmos', '', '', 0, 1, NOW(), 35260566, 'OLMOS ORTIZ ESMERALDA', 'ASESOR OPERATIVO', 'POPULAR', 'subdirector.popular@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'elsa.martinez', '', '', 0, 1, NOW(), 20855749, 'MARTINEZ BAQUERO ELSA', 'ASESOR OPERATIVO', 'GUAYABETAL', 'subdirector.guayabetal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'lopez.', '', '', 0, 1, NOW(), 1123566026, 'MOGOLLON LOPEZ ANGIE LORENA', 'CAJERO', 'VISTAHERMOSA', 'cajero-01.vistahermosa@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'luz.gutierrez', '', '', 0, 1, NOW(), 40449525, 'GUTIERREZ RODRIGUEZ LUZ YADITH', 'CAJERO', 'GRANADA', 'cajero-01.granada@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'nelson.ramirez', '', '', 0, 1, NOW(), 80384318, 'RAMIREZ CELIS NELSON', 'GERENTE COMERCIAL', 'ADMINISTRATIVA', 'gerente.comercial@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'cristian.quintero', '', '', 0, 1, NOW(), 1006776484, 'QUINTERO PRADA CRISTIAN SAID', 'ANALISTA DE DESARROLLO T.I', 'ADMINISTRATIVA', 'analista.desarrolloti@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'jorge.rodriguez', '', '', 0, 1, NOW(), 17344724, 'RODRIGUEZ CASTRO JORGE ELIECER', 'CAJERO', 'PRINCIPAL', 'cajero-01.principal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'lina.diaz', '', '', 0, 1, NOW(), 1121420102, 'DIAZ MARTINEZ LINA FERNANDA', 'ASESOR COMERCIAL', 'PUERTO RICO', 'ase.comercial-01.puertorico@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'leidy.ruiz', '', '', 0, 1, NOW(), 1121842755, 'RUIZ ORTIZ LEIDY XIOMARA', 'AUXILIAR DE GARANTIAS', 'ADMINISTRATIVA', 'auxiliar.garantias@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'nancy.romero', '', '', 0, 1, NOW(), 40411313, 'ROMERO GUTIERREZ NANCY', 'DIRECTOR DE CREDITO Y CARTERA', 'ADMINISTRATIVA', 'director.credito-cartera@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'ardila.', '', '', 0, 1, NOW(), 1122654313, 'MONTEALEGRE ARDILA KEVIN ARTURO', 'ANALISTA CONTABLE', 'ADMINISTRATIVA', 'analista.contable-01@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'mayerly.lopez', '', '', 0, 1, NOW(), 1121891072, 'LOPEZ CONTRERAS MAYERLY', 'ANALISTA DE NOMINA', 'ADMINISTRATIVA', 'analista.nomina@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'karla.caicedo', '', '', 0, 1, NOW(), 1090515215, 'CAICEDO VELANDIA KARLA EILEEN', 'ANALISTA DE CARTERA', 'ADMINISTRATIVA', 'analista.cartera@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'karol.bohorquez', '', '', 0, 1, NOW(), 1006794410, 'BOHORQUEZ GOMEZ KAROL LICETH', 'ASESOR OPERATIVO', 'PUERTO GAITAN', 'subdirector.gaitan@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'magdalena.tibay', '', '', 0, 1, NOW(), 40443033, 'TIBAY MALPICA MAGDALENA', 'CAJERO', 'POPULAR', 'cajero-01.popular@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'juan.rodriguez', '', '', 0, 1, NOW(), 1010124054, 'RODRIGUEZ DUARTE JUAN DAVID', 'SUPERNUMERARIO', 'ADMINISTRATIVA', 'supernumerario1@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'brayan.valencia', '', '', 0, 1, NOW(), 1084330189, 'VALENCIA CABALLERO BRAYAN ALEJANDRO', 'ASESOR OPERATIVO', 'ADMINISTRATIVA', 'subdirector.acacias@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'andres.moreno', '', '', 0, 1, NOW(), 1193074884, 'MORENO ARAGON ANDRES JULIAN', 'SUPERNUMERARIO', 'ADMINISTRATIVA', 'supernumerario2@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'viviana.parra', '', '', 0, 1, NOW(), 1121864336, 'PARRA PINTO VIVIANA MARCELA', 'ANALISTA DE PAGADURIA I', 'ADMINISTRATIVA', 'analista.pagaduria@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'nohora.acosta', '', '', 0, 1, NOW(), 1121833196, 'ACOSTA CAICEDO NOHORA CRISTINA', 'OFICIAL DE CUMPLIMIENTO', 'ADMINISTRATIVA', 'oficial.cumplimiento@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'carlos.ortiz', '', '', 0, 1, NOW(), 1006442329, 'ORTIZ ANGEL CARLOS DANIEL', 'ANALISTA DE SOPORTE TECNICO', 'ADMINISTRATIVA', 'analista.soporte.tecnico@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'gina.baquero', '', '', 0, 1, NOW(), 40411375, 'BAQUERO CALDERON GINA MARICELA', 'GERENTE DE INNOVACION Y TRANSFORMACION', 'ADMINISTRATIVA', 'gerente.innovacion-transformacion@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'erika.marulanda', '', '', 0, 1, NOW(), 1121930576, 'MARULANDA LEAL ERIKA JOHANA', 'ANALISTA TALENTO HUMANO', 'ADMINISTRATIVA', 'analista.talento.humano@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'leidy.arcila', '', '', 0, 1, NOW(), 1121962404, 'ARCILA CUESTA LEIDY VIVIANA', 'ANALISTA SERVICIOS ADMINISTRATIVOS', 'ADMINISTRATIVA', 'analista.administrativo-01@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'castillo.lina', '', '', 0, 1, NOW(), 1010144049, 'LINA FERNANDA CASTILLO VARGAS', 'CAJERO', 'BARRANCA DE UPIA', 'cajero-01.barranca@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'jhon.velez', '', '', 0, 1, NOW(), 1121958185, 'VELEZ BARRERA JHON OSCAR', 'ANALISTA DE CANALES', 'ADMINISTRATIVA', 'cajero-01.barranca2@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'andrea.ramirez2', '', '', 0, 1, NOW(), 46379141, 'RAMIREZ AVELLA ANDREA PATRICIA', 'ASESOR MICROFINANZAS', 'YOPAL', 'ase.externo-02.yopal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'andres.giraldo', '', '', 0, 1, NOW(), 1006692289, 'GIRALDO RODRIGUEZ ANDRES FELIPE', 'ASESOR MICROFINANZAS', 'MESETAS', 'ase.externo-01.mesetas@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'karla.castro', '', '', 0, 1, NOW(), 1004246876, 'CASTRO PARRA KARLA STEFANIA', 'ASESOR MICROFINANZAS', 'ACACIAS', 'ase.externo-01.acacias@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'yina.gualtero', '', '', 0, 1, NOW(), 1080180628, 'GUALTERO OVIEDO YINA PAOLA', 'ASESOR MICROFINANZAS', 'PORFIA', 'ase.externo-02.porfia@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'diana.araujo', '', '', 0, 1, NOW(), 1127391057, 'ARAUJO CASTANEDA DIANA MIRLEY', 'ASESOR OPERATIVO', 'BARRANCA DE UPIA', 'subdirector.barranca@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'julian.gutierrez', '', '', 0, 1, NOW(), 1122129294, 'GUTIERREZ PENA JULIAN ROLANDO', 'DIRECTOR DE AGENCIA', 'MONTECARLO', 'director.montecarlo@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'brigitte.tello', '', '', 0, 1, NOW(), 40412062, 'TELLO PATINO BRIGITTE HASBLEYDY', 'LIDER DE SOPORTE TECNICO', 'ADMINISTRATIVA', 'lider.soporte.tecnico@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'silvia.santamaria', '', '', 0, 1, NOW(), 1120505821, 'SANTAMARIA CALENO SILVIA TATIANA', 'CAJERO', 'PUERTO GAITAN', 'cajero-01.gaitan@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'wilson.nino', '', '', 0, 1, NOW(), 80770705, 'NINO MONTANEZ WILSON FERNANDO', 'OFICIAL DE RIESGOS', 'ADMINISTRATIVA', 'oficial.riesgos@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'laura.nino', '', '', 0, 1, NOW(), 1002741258, 'NINO GUTIERREZ LAURA DAYANA', 'ASESOR COMERCIAL', 'YOPAL', 'ase.comercial-01.yopal@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'diana.canon', '', '', 0, 1, NOW(), 1014180757, 'CANON MAHECHA DIANA MARCELA', 'COORDINADOR DE CREDITO', 'ADMINISTRATIVA', 'coordinador.credito@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'orlando.caguenas', '', '', 0, 1, NOW(), 3277132, 'CAGUENAS MOJICA ORLANDO', 'AUXILIAR DE CREDITO', 'ADMINISTRATIVA', 'auxiliar.credito-03@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'lendy.patino', '', '', 0, 1, NOW(), 1118200342, 'PATINO RUIZ LENDY FERNANDA', 'ASESOR MICROFINANZAS', 'VILLANUEVA', 'ase.externo-01.villanueva@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'luisa.fajardo', '', '', 0, 1, NOW(), 1121908380, 'FAJARDO PINEROS LUISA FERNANDA', 'AUXILIAR GESTION DOCUMENTAL', 'POPULAR', 'aux.gest.documental-01@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'lina.pedraza', '', '', 0, 1, NOW(), 1121902019, 'PEDRAZA DUENAS LINA MARIA', 'ANALISTA DE CONTROL TRANSACCIONAL', 'ADMINISTRATIVA', 'analista.controltransaccional-03@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'juan.nino', '', '', 0, 1, NOW(), 1007769732, 'NINO ORTIZ JUAN DAVID', 'ASESOR MICROFINANZAS', 'PORFIA', 'ase.externo-01.porfia@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'estefania.rey', '', '', 0, 1, NOW(), 1012332037, 'REY DUENAS ESTEFANIA', 'AUXILIAR DE CARTERA', 'ADMINISTRATIVA', 'aux.operativo.cartera@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'karen.rincon', '', '', 0, 1, NOW(), 1096700222, 'RINCON MARTINEZ KAREN DAYANA', 'APRENDIZ SENA', 'ADMINISTRATIVA', 'aprendiz.consultas@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'maira.pedraza', '', '', 0, 1, NOW(), 1122653834, 'PEDRAZA CUADRADO MAIRA TATIANA', 'COORDINADOR DE SEGURIDAD Y SALUD EN EL TRABAJO', 'ADMINISTRATIVA', 'coordinador.sst@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'ricaurte.leidy', '', '', 0, 1, NOW(), 1124830343, 'LEIDY CAROLINA RICAURTE OLIVO', 'ASESOR MICROFINANZAS', 'PUERTO GAITAN', 'ase.externo-01.gaitan@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'moreno.diego', '', '', 0, 1, NOW(), 1121926279, 'DIEGO ARMANDO MORENO PENARETE', 'ASESOR MICROFINANZAS', 'MONTECARLO', 'ase.externo-01.montecarlo@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'ocampoo.nayely', '', '', 0, 1, NOW(), 1124244327, 'NAYELY HERNANDEZ OCAMPOO', 'ASESOR COMERCIAL', 'GRANADA', 'ase.comercial-02.granada@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'carlos.mora', '', '', 0, 1, NOW(), 86063061, 'MORA CHISCO CARLOS ENRIQUE', 'LIDER DE MICROFINANZAS', 'ADMINISTRATIVA', 'lider.microfinanzas@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'cesar.chilito', '', '', 0, 1, NOW(), 86042454, 'CHILITO VARGAS CESAR AUGUSTO', 'DIRECTOR DE AGENCIA', 'ACACIAS', 'director.acacias@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'jerson.loaiza', '', '', 0, 1, NOW(), 1124192051, 'LOAIZA FIRIGUA JERSON CAMILO', 'ASESOR MICROFINANZAS', 'BARRANCA DE UPIA', 'ase.externo-01.barranca@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'daniela.acevedo', '', '', 0, 1, NOW(), 1006771797, 'ACEVEDO DUQUE DANIELA YISED', 'ANALISTA DE CREDITO', 'ADMINISTRATIVA', 'analista.credito-01@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'jhojan.vanegas', '', '', 0, 1, NOW(), 1123560666, 'VANEGAS FORERO JHOJAN DAVID', 'ASESOR MICROFINANZAS', 'VISTAHERMOSA', 'ase.externo-01.vistahermosa@congente.coop', 1, NULL, 'colaborador'),
  ('pbkdf2_sha256$870000$Jp57OrH4x7QokEnWKnXZWk$RKSpLOkbjfQSbZ05VIyYcqSLxJKP0Y7pxeGgtW/ycXs=', NULL, 0, 'deisy.castro', '', '', 0, 1, NOW(), 1003649783, 'CASTRO REY DEISY YISELA', 'COORDINADOR COBRANZA', 'ADMINISTRATIVA', 'coordinador.cobranza@congente.coop', 1, NULL, 'colaborador');
-- ==============================================================================
-- VERIFICACIÓN - Ejecutar para confirmar que los datos se insertaron correctamente
-- ==============================================================================
SELECT 'TipoSoporte' as tabla, COUNT(*) as registros FROM tickets_tiposoporte
UNION ALL
SELECT 'AgenciaCorresponsal', COUNT(*) FROM tickets_agenciacorresponsal
UNION ALL
SELECT 'AreaAdministrativa', COUNT(*) FROM tickets_areaadministrativa
UNION ALL
SELECT 'MotivoCierre', COUNT(*) FROM tickets_motivocierre
UNION ALL
SELECT 'Ticket_estado', COUNT(*) FROM tickets_ticket_estado
UNION ALL
SELECT 'Ticket_prioridad', COUNT(*) FROM tickets_ticket_prioridad;




