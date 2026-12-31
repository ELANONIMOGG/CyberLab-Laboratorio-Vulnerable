<?php
// Web Starter - Laboratorio de SQL Injection vulnerable (diseñado para pentesting)
// AVISO: Este código es INSEGUTO y solo debe usarse en laboratorios aislados.

$conn = new mysqli("db", "root", "root", "testdb");

// Buscar usuario por ID desde el parámetro GET
if (isset($_GET['id'])) {
    $id = $_GET['id'];
    // VULNERABLE: concatenación directa sin parametrización
    $query = "SELECT * FROM users WHERE id = $id";
    $result = $conn->query($query);

    if ($result && $result->num_rows > 0) {
        $row = $result->fetch_assoc();
        echo "<h2>Usuario: " . htmlspecialchars($row['name']) . "</h2>";
        echo "<p>Usuario: " . htmlspecialchars($row['username']) . "</p>";
    } else {
        echo "<p>No se encontró el usuario con el id especificado.</p>";
    }
} else {
    echo "<h1>Web Starter - SQL Injection</h1>";
    echo "<p>Intenta consultar usuarios. Ejemplo: <a href='?id=1'>?id=1</a></p>";
}
?>
