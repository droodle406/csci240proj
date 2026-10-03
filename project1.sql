-- MySQL dump 10.13  Distrib 8.4.11, for Linux (x86_64)
--
-- Host: localhost    Database: regimental_db
-- ------------------------------------------------------
-- Server version	8.4.11-0ubuntu0.26.04.1

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `BattleLbs`
--

DROP TABLE IF EXISTS `BattleLbs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `BattleLbs` (
  `battle_id` int NOT NULL,
  `username` varchar(50) NOT NULL,
  `kills` int NOT NULL,
  `deaths` int NOT NULL,
  PRIMARY KEY (`battle_id`,`username`),
  KEY `username` (`username`),
  CONSTRAINT `BattleLbs_ibfk_1` FOREIGN KEY (`battle_id`) REFERENCES `Battles` (`battle_id`),
  CONSTRAINT `BattleLbs_ibfk_2` FOREIGN KEY (`username`) REFERENCES `Players` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `BattleLbs`
--

LOCK TABLES `BattleLbs` WRITE;
/*!40000 ALTER TABLE `BattleLbs` DISABLE KEYS */;
INSERT INTO `BattleLbs` VALUES (1,'AndrewVonYorck',13,43),(1,'ConrVonYorck',74,63),(1,'golubian',48,24),(1,'PaulVonYorck',45,32),(2,'AndrewVonYorck',83,46),(2,'ConrVonYorck',12,55),(2,'DarkieVonYorck',22,48);
/*!40000 ALTER TABLE `BattleLbs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Battles`
--

DROP TABLE IF EXISTS `Battles`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `Battles` (
  `battle_id` int NOT NULL AUTO_INCREMENT,
  `leader_username` varchar(50) NOT NULL,
  `battle_date` date NOT NULL,
  `map` varchar(100) NOT NULL,
  `rally` int NOT NULL,
  PRIMARY KEY (`battle_id`),
  KEY `leader_username` (`leader_username`),
  CONSTRAINT `Battles_ibfk_1` FOREIGN KEY (`leader_username`) REFERENCES `Leaders` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Battles`
--

LOCK TABLES `Battles` WRITE;
/*!40000 ALTER TABLE `Battles` DISABLE KEYS */;
INSERT INTO `Battles` VALUES (1,'AndrewVonYorck','2026-10-02','Waterloo',4),(2,'ConrVonYorck','2026-10-03','La Haye Saint',3);
/*!40000 ALTER TABLE `Battles` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Company`
--

DROP TABLE IF EXISTS `Company`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `Company` (
  `nickname` varchar(50) NOT NULL,
  `skill` enum('Depot','Fusilier','Fus-Spec','Specialist') DEFAULT NULL,
  `type` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`nickname`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Company`
--

LOCK TABLES `Company` WRITE;
/*!40000 ALTER TABLE `Company` DISABLE KEYS */;
INSERT INTO `Company` VALUES ('Dona Urraca','Fusilier','Fusileros'),('Eufemia del Barco','Depot','Deposito'),('Maria de la Vega','Fus-Spec','Cazadores'),('San Miguel Arcangel','Fusilier','Fusileros'),('Santa Lucia','Specialist','Granaderos');
/*!40000 ALTER TABLE `Company` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Leaders`
--

DROP TABLE IF EXISTS `Leaders`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `Leaders` (
  `username` varchar(50) NOT NULL,
  `level` enum('nco','junior','main') NOT NULL,
  `db_permission_status` varchar(20) NOT NULL,
  PRIMARY KEY (`username`),
  CONSTRAINT `Leaders_ibfk_1` FOREIGN KEY (`username`) REFERENCES `Players` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Leaders`
--

LOCK TABLES `Leaders` WRITE;
/*!40000 ALTER TABLE `Leaders` DISABLE KEYS */;
INSERT INTO `Leaders` VALUES ('AndrewVonYorck','main','admin'),('ConrVonYorck','junior','standard'),('DarkieVonYorck','nco','standard'),('PaulVonYorck','nco','admin');
/*!40000 ALTER TABLE `Leaders` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Players`
--

DROP TABLE IF EXISTS `Players`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `Players` (
  `username` varchar(50) NOT NULL,
  `timezone` varchar(5) DEFAULT NULL,
  `company` varchar(50) DEFAULT NULL,
  `playerrank` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`username`),
  KEY `company` (`company`),
  CONSTRAINT `Players_ibfk_1` FOREIGN KEY (`company`) REFERENCES `Company` (`nickname`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Players`
--

LOCK TABLES `Players` WRITE;
/*!40000 ALTER TABLE `Players` DISABLE KEYS */;
INSERT INTO `Players` VALUES ('AndrewVonYorck','MST','Santa Lucia','Coronel'),('Blacksound07','CST','Santa Lucia','Cabo'),('ConrVonYorck','EST','Santa Lucia','Teniente'),('DarkieVonYorck','EST','Maria de la Vega','Soldado'),('golubian','EST','San Miguel Arcangel',' Cabo Primero'),('PaulVonYorck','EST','Dona Urraca','Teniente Coronel');
/*!40000 ALTER TABLE `Players` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-10-03  2:53:06
