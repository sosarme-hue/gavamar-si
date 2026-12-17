<?php
// Recibe el formulario «Añade tu negocio» de gavamar.si y lo envía por correo con los archivos adjuntos.
// Límites: hasta 5 archivos, 8 MB en total. Tipos: JPG, PNG, WEBP, GIF, PDF, DOC, DOCX.

$DESTINO = 'info@guias.ai';
$REMITE  = 'no-reply@gavamar.si';
$VOLVER  = '/anade-tu-negocio/';
$MAX_ARCHIVOS = 5;
$MAX_TOTAL = 8 * 1024 * 1024;
$TIPOS = [
  'jpg' => ['image/jpeg'], 'jpeg' => ['image/jpeg'], 'png' => ['image/png'], 'webp' => ['image/webp'],
  'gif' => ['image/gif'], 'pdf' => ['application/pdf'],
  'doc' => ['application/msword', 'application/octet-stream'],
  'docx' => ['application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'application/zip', 'application/octet-stream'],
];

function volver($estado) {
  global $VOLVER;
  header('Location: ' . $VOLVER . '?envio=' . urlencode($estado) . '#formulario', true, 303);
  exit;
}
function limpio($v, $max = 2000) {
  $v = trim((string)($v ?? ''));
  $v = str_replace(["\r\n", "\r"], "\n", $v);
  return mb_substr($v, 0, $max);
}
function linea($v, $max = 200) { return str_replace(["\n", "\r"], ' ', limpio($v, $max)); }

if ($_SERVER['REQUEST_METHOD'] !== 'POST') volver('error');
if (!empty($_POST['web_empresa'])) volver('ok');            // campo trampa para robots
if (empty($_POST['t']) || (time() - (int)$_POST['t']) < 4) volver('error');

$d = [
  'Nombre del negocio' => linea($_POST['nombre'] ?? ''),
  'Categoría'          => linea($_POST['categoria'] ?? ''),
  'Dirección'          => linea($_POST['direccion'] ?? ''),
  'Teléfono'           => linea($_POST['telefono'] ?? '', 40),
  'Web o redes'        => linea($_POST['web'] ?? ''),
  'Correo'             => linea($_POST['email'] ?? '', 120),
  'Descripción y horario' => limpio($_POST['descripcion'] ?? '', 4000),
];
foreach (['Nombre del negocio', 'Categoría', 'Dirección', 'Teléfono', 'Correo', 'Descripción y horario'] as $k) {
  if ($d[$k] === '') volver('faltan');
}
if (empty($_POST['privacidad'])) volver('faltan');
if (!filter_var($d['Correo'], FILTER_VALIDATE_EMAIL)) volver('correo');

// Archivos
$adj = [];
$total = 0;
if (!empty($_FILES['adjuntos']) && is_array($_FILES['adjuntos']['name'])) {
  $n = count($_FILES['adjuntos']['name']);
  $finfo = new finfo(FILEINFO_MIME_TYPE);
  for ($i = 0; $i < $n; $i++) {
    $err = $_FILES['adjuntos']['error'][$i];
    if ($err === UPLOAD_ERR_NO_FILE) continue;
    if ($err !== UPLOAD_ERR_OK) volver('archivos');
    if (count($adj) >= $MAX_ARCHIVOS) volver('archivos');
    $tmp = $_FILES['adjuntos']['tmp_name'][$i];
    $size = (int)$_FILES['adjuntos']['size'][$i];
    $total += $size;
    if ($total > $MAX_TOTAL || !is_uploaded_file($tmp)) volver('archivos');
    $nombre = preg_replace('/[^A-Za-z0-9._-]+/', '_', basename($_FILES['adjuntos']['name'][$i]));
    $ext = strtolower(pathinfo($nombre, PATHINFO_EXTENSION));
    $mime = $finfo->file($tmp);
    if (!isset($TIPOS[$ext]) || !in_array($mime, $TIPOS[$ext], true)) volver('tipo');
    $adj[] = ['nombre' => $nombre ?: ('archivo' . $i . '.' . $ext), 'mime' => $mime, 'datos' => file_get_contents($tmp)];
  }
}

// Correo
$texto = "Nueva solicitud de alta en Gavà Mar Sí (gavamar.si)\n\n";
foreach ($d as $k => $v) $texto .= $k . ': ' . $v . "\n";
$texto .= "\nArchivos adjuntos: " . count($adj) . "\nEnviado el " . date('d/m/Y H:i') . "\n";

$asunto = '=?UTF-8?B?' . base64_encode('Alta de negocio en Gavà Mar Sí: ' . $d['Nombre del negocio']) . '?=';
$limite = 'gm_' . bin2hex(random_bytes(12));
$cab  = 'From: =?UTF-8?B?' . base64_encode('Gavà Mar Sí') . "?= <$REMITE>\r\n";
$cab .= 'Reply-To: ' . $d['Correo'] . "\r\n";
$cab .= "MIME-Version: 1.0\r\n";
$cab .= "Content-Type: multipart/mixed; boundary=\"$limite\"\r\n";

$cuerpo  = "--$limite\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n";
$cuerpo .= chunk_split(base64_encode($texto)) . "\r\n";
foreach ($adj as $a) {
  $cuerpo .= "--$limite\r\nContent-Type: {$a['mime']}; name=\"{$a['nombre']}\"\r\n";
  $cuerpo .= "Content-Transfer-Encoding: base64\r\nContent-Disposition: attachment; filename=\"{$a['nombre']}\"\r\n\r\n";
  $cuerpo .= chunk_split(base64_encode($a['datos'])) . "\r\n";
}
$cuerpo .= "--$limite--\r\n";

$ok = mail($DESTINO, $asunto, $cuerpo, $cab, '-f' . $REMITE);
volver($ok ? 'ok' : 'error');
