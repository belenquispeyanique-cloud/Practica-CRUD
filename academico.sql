-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 01-12-2026 a las 02:22:50
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `academico`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `carreras`
--

CREATE TABLE `carreras` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `descripcion` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `carreras`
--

INSERT INTO `carreras` (`id`, `nombre`, `descripcion`) VALUES
(1, 'Ingeniería en Sistemas', 'Desarrollo de software, redes y bases de datos.'),
(2, 'Administración de Empresas', 'Gestión, finanzas y liderazgo organizacional.'),
(3, 'Diseño Gráfico', 'Identidad visual, diseño editorial y multimedia.'),
(4, 'Informatica', 'Carrera de la FCPN de la UMSA');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `estudiantes`
--

CREATE TABLE `estudiantes` (
  `id` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `apellido` varchar(80) NOT NULL,
  `correo` varchar(120) NOT NULL,
  `carrera_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `estudiantes`
--

INSERT INTO `estudiantes` (`id`, `nombre`, `apellido`, `correo`, `carrera_id`) VALUES
(1, 'Ana', 'García López', 'ana.garcia@correo.com', 1),
(2, 'Luis', 'Martínez Ruiz', 'luis.martinez@correo.com', 1),
(3, 'María', 'Hernández Cruz', 'maria.hernandez@correo.com', 1),
(4, 'Carlos', 'López Mendoza', 'carlos.lopez@correo.com', 1),
(5, 'Sofía', 'Ramírez Torres', 'sofia.ramirez@correo.com', 1),
(7, 'Lucía', 'Castillo Romero', 'lucia.castillo@correo.com', 2),
(8, 'Pedro', 'Sánchez Ortiz', 'pedro.sanchez@correo.com', 2),
(9, 'Valeria', 'Morales Díaz', 'valeria.morales@correo.com', 2),
(10, 'Diego', 'Rojas Navarro', 'diego.rojas@correo.com', 2),
(11, 'Camila', 'Vargas Peña', 'camila.vargas@correo.com', 3),
(12, 'Andrés', 'Gutiérrez Silva', 'andres.gutierrez@correo.com', 3),
(13, 'Fernanda', 'Ponce Aguilar', 'fernanda.ponce@correo.com', 3),
(14, 'Miguel', 'Herrera Salinas', 'miguel.herrera@correo.com', 3),
(15, 'Daniela', 'Cruz Quispe', 'daniela.cruz@correo.com', 3),
(16, 'Belen', 'Quispe Yanique', 'bquispe27@umsa.bo', 3),
(17, 'Moises Ricardo', 'Mariño Fernandez', 'mrmarino@umsa.bo', 4);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `carreras`
--
ALTER TABLE `carreras`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indices de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `correo` (`correo`),
  ADD KEY `fk_estudiante_carrera` (`carrera_id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `carreras`
--
ALTER TABLE `carreras`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=18;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD CONSTRAINT `fk_estudiante_carrera` FOREIGN KEY (`carrera_id`) REFERENCES `carreras` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
