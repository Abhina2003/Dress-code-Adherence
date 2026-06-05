-- phpMyAdmin SQL Dump
-- version 2.11.6
-- http://www.phpmyadmin.net
--
-- Host: localhost
-- Generation Time: May 05, 2024 at 08:04 AM
-- Server version: 5.0.51
-- PHP Version: 5.2.6

SET SQL_MODE="NO_AUTO_VALUE_ON_ZERO";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `dress_code`
--

-- --------------------------------------------------------

--
-- Table structure for table `dc_admin`
--

CREATE TABLE `dc_admin` (
  `username` varchar(20) NOT NULL,
  `password` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `dc_admin`
--

INSERT INTO `dc_admin` (`username`, `password`) VALUES
('admin', 'admin');

-- --------------------------------------------------------

--
-- Table structure for table `dc_department`
--

CREATE TABLE `dc_department` (
  `id` int(11) NOT NULL,
  `department` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `dc_department`
--

INSERT INTO `dc_department` (`id`, `department`) VALUES
(1, 'CSE'),
(2, 'IT'),
(3, 'MCA'),
(4, 'MSc'),
(5, 'BCA'),
(6, 'BSc');

-- --------------------------------------------------------

--
-- Table structure for table `dc_face`
--

CREATE TABLE `dc_face` (
  `id` int(11) NOT NULL,
  `sid` int(11) NOT NULL,
  `face_img` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `dc_face`
--

INSERT INTO `dc_face` (`id`, `sid`, `face_img`) VALUES
(1, 1, 'F1ss1.jpeg'),
(2, 1, 'F2ss2.jpg'),
(3, 1, 'F3ss3.jpg'),
(4, 1, 'F4ss4.jpg'),
(5, 2, 'F5rr1.jpg'),
(6, 2, 'F6rr2.jpg'),
(7, 2, 'F7rr3.jpg'),
(8, 2, 'F8rr4.jpg'),
(9, 1, 'F9ss3.jpg'),
(10, 1, 'F10ss2.jpg'),
(11, 1, 'F11ss1.jpg'),
(12, 2, 'F12rr1.jpg'),
(13, 2, 'F13rr2.jpg'),
(14, 2, 'F14rr3.jpg'),
(15, 3, 'F15e1.jpg'),
(16, 3, 'F16e2.jpg'),
(17, 3, 'F17e3.jpg'),
(18, 3, 'F18e4.jpg'),
(19, 3, 'F19e8.jpg'),
(20, 3, 'F20e6.jpg'),
(21, 3, 'F21e7.jpg'),
(22, 4, 'F22g1.jpg'),
(23, 4, 'F23g2.jpg'),
(24, 4, 'F24g3.jpg'),
(25, 5, 'F25f1.jpg'),
(26, 5, 'F26f2.jpg'),
(27, 5, 'F27f3.jpg'),
(28, 5, 'F28f4.jpg'),
(29, 5, 'F29f5.jpg'),
(30, 5, 'F30h7.jpg'),
(31, 5, 'F31f8.jpg'),
(32, 6, 'F32h1.jpg'),
(33, 6, 'F33h2.jpg'),
(34, 6, 'F34h3.jpg'),
(35, 6, 'F35h4.jpg'),
(36, 6, 'F36h5.jpg'),
(37, 6, 'F37h6.jpg'),
(38, 6, 'F38h7.jpg'),
(39, 6, 'F39h8.jpg'),
(40, 7, 'F40i1.jpg'),
(41, 7, 'F41i2.jpg'),
(42, 7, 'F42i3.jpg'),
(43, 7, 'F43i4.jpg'),
(44, 7, 'F44i5.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `dc_report`
--

CREATE TABLE `dc_report` (
  `id` int(11) NOT NULL,
  `dept` varchar(20) NOT NULL,
  `message` varchar(100) NOT NULL,
  `rdate` varchar(20) NOT NULL,
  `dtime` timestamp NOT NULL default CURRENT_TIMESTAMP on update CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `dc_report`
--

INSERT INTO `dc_report` (`id`, `dept`, `message`, `rdate`, `dtime`) VALUES
(1, 'CSE', 'RegNo: 102, Ramesh has uniform not weared!!', '04-05-2024', '2024-05-04 08:30:26'),
(2, 'CSE', 'RegNo: 101, Ganeshkumar has uniform not weared!!', '04-05-2024', '2024-05-04 08:30:34');

-- --------------------------------------------------------

--
-- Table structure for table `dc_staff`
--

CREATE TABLE `dc_staff` (
  `id` int(11) NOT NULL,
  `name` varchar(20) NOT NULL,
  `mobile` bigint(20) NOT NULL,
  `email` varchar(40) NOT NULL,
  `location` varchar(40) NOT NULL,
  `uname` varchar(20) NOT NULL,
  `pass` varchar(20) NOT NULL,
  `stype` varchar(20) NOT NULL,
  `rdate` varchar(15) NOT NULL,
  `dept` varchar(20) NOT NULL,
  UNIQUE KEY `uname` (`uname`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `dc_staff`
--

INSERT INTO `dc_staff` (`id`, `name`, `mobile`, `email`, `location`, `uname`, `pass`, `stype`, `rdate`, `dept`) VALUES
(1, 'Ravi', 9894442716, 'ravi@gmail.com', 'SS Nagar, Chennai', 'SS1', '123456', 'HOD', '03-05-2024', 'CSE');

-- --------------------------------------------------------

--
-- Table structure for table `dc_student`
--

CREATE TABLE `dc_student` (
  `id` int(11) NOT NULL,
  `name` varchar(20) NOT NULL,
  `address` varchar(200) NOT NULL,
  `mobile` bigint(20) NOT NULL,
  `email` varchar(50) NOT NULL,
  `aadhar` varchar(20) NOT NULL,
  `dept` varchar(20) NOT NULL,
  `year` varchar(20) NOT NULL,
  `rdate` varchar(20) NOT NULL,
  `face_st` int(11) NOT NULL,
  `fimg` varchar(100) NOT NULL,
  `otp` varchar(20) NOT NULL,
  `allow_st` int(11) NOT NULL,
  `regno` varchar(20) NOT NULL,
  `parent_mob` bigint(20) NOT NULL,
  UNIQUE KEY `regno` (`regno`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `dc_student`
--

INSERT INTO `dc_student` (`id`, `name`, `address`, `mobile`, `email`, `aadhar`, `dept`, `year`, `rdate`, `face_st`, `fimg`, `otp`, `allow_st`, `regno`, `parent_mob`) VALUES
(1, 'Ganeshkumar', '34,RG Nagar, Salem', 8989485552, 'ganesh@gmail.com', '256984567458', 'CSE', '2020-2024', '', 0, 'F11ss1.jpg', '', 0, '101', 9895525656),
(2, 'Ramesh', '29, GN Nagar, Karur', 8989454452, 'ramesh@gmail.com', '254894545451', 'CSE', '2020-2024', '', 0, 'F14rr3.jpg', '', 0, '102', 6344874555),
(3, 'Nirmal', '88, JJ Nagar, Namakkal', 9845454874, 'nirmal@gmail.com', '249884545645', 'CSE', '2020-2024', '', 0, 'F21e7.jpg', '', 0, '103', 8895655412),
(4, 'Sathish', '66, GG Nagar, Madurai', 8954545486, 'sathish@gmail.com', '232544784545', 'CSE', '2020-2024', '', 0, 'F24g3.jpg', '', 0, '104', 7895456456),
(5, 'Vinoth', '34,Ramji Nagar, Salem', 9994154545, 'vinoth@gmail.com', '264894845454', 'CSE', '2020-2024', '', 0, 'F31f8.jpg', '', 0, '105', 8884545421),
(6, 'Vijay', '78,Kovil St, Tanjore', 8454845121, 'vijay@gmail.com', '223565885656', 'CSE', '2020-2024', '', 0, 'F39h8.jpg', '', 0, '106', 6781212545),
(7, 'Madhan', '97,GK Nagar, Erode', 7847965656, 'madhan@gmail.com', '268787845548', 'CSE', '2020-2024', '', 0, 'F44i5.jpg', '', 0, '107', 9928783233);
