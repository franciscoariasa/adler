<?php
// 1. Conexión a la base de datos
$conexion = mysqli_connect("localhost", "root", "", "barrio_privado");

// 2. Recibir datos del formulario
$nombre = $_POST['nombre'];
$lote = $_POST['lote'];
$mensaje = $_POST['mensaje'];

// 3. Insertar en BD
$sql = "INSERT INTO reclamos (nombre, lote, mensaje) VALUES ('$nombre', '$lote', '$mensaje')";
if (mysqli_query($conexion, $sql)) {
    $ticket = mysqli_insert_id($conexion); // Obtenemos el ID generado
    
    // 4. Enviar Mail al Administrador
    $destinatario = "admin@barrio.com";
    $asunto = "Nuevo Reclamo - Ticket #$ticket";
    $cuerpo = "El vecino $nombre del lote $lote dice: $mensaje";
    
    // Usamos PHPMailer para mayor seguridad (recomendado)
    mail($destinatario, $asunto, $cuerpo); 

    echo "Reclamo enviado con éxito. Tu número de ticket es: #$ticket";
}
?>
