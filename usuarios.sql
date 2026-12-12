-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 12-12-2026 a las 15:33:49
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
-- Base de datos: `usuarios`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `tabla-de-usuarios`
--

CREATE TABLE `tabla-de-usuarios` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `correo` varchar(150) NOT NULL,
  `password_hash` varchar(250) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `deleted_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `tabla-de-usuarios`
--

INSERT INTO `tabla-de-usuarios` (`id`, `nombre`, `correo`, `password_hash`, `created_at`, `updated_at`, `deleted_at`) VALUES
(1, 'Prueba Editada', 'prueba@mail.com', '$argon2id$v=19$m=65536,t=3,p=4$67gTbsWYjxki/9U7V08gaw$SSrhJcF9BAWWpnpimSxeTMI9renyaE8KU/vNrqPQf+g', '2026-12-08 20:33:57', '2026-12-08 20:33:57', '2026-12-08 20:33:57'),
(2, 'rachelAponte', 'sanchez@gmail.com', '$argon2id$v=19$m=65536,t=3,p=4$yczvCD+XTCD3ClnSo0hkxQ$GHKE1iKQuhfHkMMtojv3Ve6UsJfc9jO9iCk/gAOWo2I', '2026-12-08 20:41:54', '2026-12-12 14:23:42', NULL),
(3, 'rai', 'rachel@gmail.com', '$argon2id$v=19$m=65536,t=3,p=4$O90A2W8RIeAjgKxocafWmg$o/QVhodXlE33YMMY3kY5UqISvn/HIgomjec5YtMe1As', '2026-12-08 20:42:29', '2026-12-10 15:37:56', '2026-12-10 15:37:56'),
(4, 'Rachel Sánchez', 'rachelaponte015@gmail.com', '$argon2id$v=19$m=65536,t=3,p=4$8gzdjLLH2Xd8M5UBjPh7tQ$XjZ4+43MWJ1S6qSWRT+PI5gl4plhEqYCGDU/FyK8XHY', '2026-12-10 15:09:15', '2026-12-10 15:09:15', NULL),
(5, 'Ana Torres', 'ana@example.com', '$argon2id$v=19$m=65536,t=3,p=4$hashdeprueba01', '2026-12-11 17:26:40', '2026-12-11 17:26:40', NULL),
(6, 'Carlos Ruiz', 'carlos@example.com', '$argon2id$v=19$m=65536,t=3,p=4$hashdeprueba02', '2026-12-11 17:26:40', '2026-12-11 17:26:40', NULL),
(7, 'Elena Gómez', 'elena@example.com', '$argon2id$v=19$m=65536,t=3,p=4$hashdeprueba03', '2026-12-11 17:26:40', '2026-12-11 20:33:11', '2026-12-11 20:33:11'),
(8, 'Luis Pérez', 'luis@example.com', '$argon2id$v=19$m=65536,t=3,p=4$hashdeprueba04', '2026-12-11 17:26:40', '2026-12-12 14:24:05', '2026-12-12 14:24:05'),
(9, 'Reichel', 'reiexample@gmail.com', '$argon2id$v=19$m=65536,t=3,p=4$+K0oG3hWwZTslx792B6g9g$ERW+OFIpirMiJ8C7/ZifFx2QRH7gXdoLQPS2BwsRDAU', '2026-12-12 14:19:48', '2026-12-12 14:20:47', '2026-12-12 14:20:47'),
(10, 'Carlos Mendoza', 'carlos.mendoza@ejemplo.com', '$argon2id$v=19$m=65536,t=3,p=4$MDEyMzQ1Njc4OWFiY2RlZg$7xK9mP2vL8nQ4wR1tY6uI3oP5aS8dF0gH2jK4lZ7xC9', '2026-12-12 14:27:04', '2026-12-12 14:27:04', NULL),
(11, 'Valentina Rojas', 'valentina.rojas@ejemplo.com', '$argon2id$v=19$m=65536,t=3,p=4$ZmVkY2JhOTg3NjU0MzIxMA$9bN4mK7jH2gF5dS8aP1oI4uY7tR0eW3qL6kJ9hG2fD5', '2026-12-12 14:27:04', '2026-12-12 14:27:04', NULL),
(12, 'Andrés Paredes', 'andres.paredes@ejemplo.com', '$argon2id$v=19$m=65536,t=3,p=4$YWJjZGVmMDEyMzQ1Njc4OQ$3vC6xZ9lK2jH5gF8dS1aP4oI7uY0tR3eW6qM9nB2vC5', '2026-12-12 14:27:04', '2026-12-12 14:27:04', NULL),
(13, 'Sofía Castillo', 'sofia.castillo@ejemplo.com', '$argon2id$v=19$m=65536,t=3,p=4$OTg3NjU0MzIxMGZlZGNiYQ$5tR8eW1qA4sD7fG0hJ3kL6zX9cV2bN5mQ8wE1rT4yU7', '2026-12-12 14:27:04', '2026-12-12 14:27:04', NULL),
(14, 'Mateo Villalobos', 'mateo.villalobos@ejemplo.com', '$argon2id$v=19$m=65536,t=3,p=4$c2FsdHBydWViYTIwMjZ4eQ$8uI1oP4aS7dF0gH3jK6lZ9xC2vB5nM8qW1eR4tY7uI0', '2026-12-12 14:27:04', '2026-12-12 14:27:04', NULL);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `tabla-de-usuarios`
--
ALTER TABLE `tabla-de-usuarios`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `correo` (`correo`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `tabla-de-usuarios`
--
ALTER TABLE `tabla-de-usuarios`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=15;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
