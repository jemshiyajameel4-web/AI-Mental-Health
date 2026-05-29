-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Feb 19, 2026 at 05:29 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `health`
--

-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add tbl login', 7, 'add_tbllogin'),
(26, 'Can change tbl login', 7, 'change_tbllogin'),
(27, 'Can delete tbl login', 7, 'delete_tbllogin'),
(28, 'Can view tbl login', 7, 'view_tbllogin'),
(29, 'Can add tbl patient', 8, 'add_tblpatient'),
(30, 'Can change tbl patient', 8, 'change_tblpatient'),
(31, 'Can delete tbl patient', 8, 'delete_tblpatient'),
(32, 'Can view tbl patient', 8, 'view_tblpatient'),
(33, 'Can add tbl doctor', 9, 'add_tbldoctor'),
(34, 'Can change tbl doctor', 9, 'change_tbldoctor'),
(35, 'Can delete tbl doctor', 9, 'delete_tbldoctor'),
(36, 'Can view tbl doctor', 9, 'view_tbldoctor'),
(37, 'Can add Article', 10, 'add_tblarticles'),
(38, 'Can change Article', 10, 'change_tblarticles'),
(39, 'Can delete Article', 10, 'delete_tblarticles'),
(40, 'Can view Article', 10, 'view_tblarticles'),
(41, 'Can add Video', 11, 'add_tblvideos'),
(42, 'Can change Video', 11, 'change_tblvideos'),
(43, 'Can delete Video', 11, 'delete_tblvideos'),
(44, 'Can view Video', 11, 'view_tblvideos'),
(45, 'Can add tbl feedback', 12, 'add_tblfeedback'),
(46, 'Can change tbl feedback', 12, 'change_tblfeedback'),
(47, 'Can delete tbl feedback', 12, 'delete_tblfeedback'),
(48, 'Can view tbl feedback', 12, 'view_tblfeedback'),
(49, 'Can add tbl doctor review', 13, 'add_tbldoctorreview'),
(50, 'Can change tbl doctor review', 13, 'change_tbldoctorreview'),
(51, 'Can delete tbl doctor review', 13, 'delete_tbldoctorreview'),
(52, 'Can view tbl doctor review', 13, 'view_tbldoctorreview'),
(53, 'Can add Question', 14, 'add_tblquestions'),
(54, 'Can change Question', 14, 'change_tblquestions'),
(55, 'Can delete Question', 14, 'delete_tblquestions'),
(56, 'Can view Question', 14, 'view_tblquestions'),
(57, 'Can add tbl profile', 15, 'add_tblprofile'),
(58, 'Can change tbl profile', 15, 'change_tblprofile'),
(59, 'Can delete tbl profile', 15, 'delete_tblprofile'),
(60, 'Can view tbl profile', 15, 'view_tblprofile'),
(61, 'Can add tbl patient doctor', 16, 'add_tblpatientdoctor'),
(62, 'Can change tbl patient doctor', 16, 'change_tblpatientdoctor'),
(63, 'Can delete tbl patient doctor', 16, 'delete_tblpatientdoctor'),
(64, 'Can view tbl patient doctor', 16, 'view_tblpatientdoctor'),
(65, 'Can add tbl response', 17, 'add_tblresponse'),
(66, 'Can change tbl response', 17, 'change_tblresponse'),
(67, 'Can delete tbl response', 17, 'delete_tblresponse'),
(68, 'Can view tbl response', 17, 'view_tblresponse'),
(69, 'Can add tbl patient history', 18, 'add_tblpatienthistory'),
(70, 'Can change tbl patient history', 18, 'change_tblpatienthistory'),
(71, 'Can delete tbl patient history', 18, 'delete_tblpatienthistory'),
(72, 'Can view tbl patient history', 18, 'view_tblpatienthistory'),
(73, 'Can add tbl chat', 19, 'add_tblchat'),
(74, 'Can change tbl chat', 19, 'change_tblchat'),
(75, 'Can delete tbl chat', 19, 'delete_tblchat'),
(76, 'Can view tbl chat', 19, 'view_tblchat'),
(77, 'Can add Assessment Result', 20, 'add_tblassessmentresult'),
(78, 'Can change Assessment Result', 20, 'change_tblassessmentresult'),
(79, 'Can delete Assessment Result', 20, 'delete_tblassessmentresult'),
(80, 'Can view Assessment Result', 20, 'view_tblassessmentresult');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user`
--

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_groups`
--

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_user_permissions`
--

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(10, 'adminmental', 'tblarticles'),
(14, 'adminmental', 'tblquestions'),
(11, 'adminmental', 'tblvideos'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(20, 'sentio', 'tblassessmentresult'),
(19, 'sentio', 'tblchat'),
(9, 'sentio', 'tbldoctor'),
(13, 'sentio', 'tbldoctorreview'),
(12, 'sentio', 'tblfeedback'),
(7, 'sentio', 'tbllogin'),
(8, 'sentio', 'tblpatient'),
(16, 'sentio', 'tblpatientdoctor'),
(18, 'sentio', 'tblpatienthistory'),
(15, 'sentio', 'tblprofile'),
(17, 'sentio', 'tblresponse'),
(6, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2026-01-15 05:28:27.196828'),
(2, 'auth', '0001_initial', '2026-01-15 05:28:27.597009'),
(3, 'admin', '0001_initial', '2026-01-15 05:28:27.714000'),
(4, 'admin', '0002_logentry_remove_auto_add', '2026-01-15 05:28:27.722992'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2026-01-15 05:28:27.738439'),
(6, 'contenttypes', '0002_remove_content_type_name', '2026-01-15 05:28:27.779805'),
(7, 'auth', '0002_alter_permission_name_max_length', '2026-01-15 05:28:27.827869'),
(8, 'auth', '0003_alter_user_email_max_length', '2026-01-15 05:28:27.842944'),
(9, 'auth', '0004_alter_user_username_opts', '2026-01-15 05:28:27.849798'),
(10, 'auth', '0005_alter_user_last_login_null', '2026-01-15 05:28:27.876330'),
(11, 'auth', '0006_require_contenttypes_0002', '2026-01-15 05:28:27.879321'),
(12, 'auth', '0007_alter_validators_add_error_messages', '2026-01-15 05:28:27.880830'),
(13, 'auth', '0008_alter_user_username_max_length', '2026-01-15 05:28:27.909945'),
(14, 'auth', '0009_alter_user_last_name_max_length', '2026-01-15 05:28:27.922885'),
(15, 'auth', '0010_alter_group_name_max_length', '2026-01-15 05:28:27.922885'),
(16, 'auth', '0011_update_proxy_permissions', '2026-01-15 05:28:27.944645'),
(17, 'auth', '0012_alter_user_first_name_max_length', '2026-01-15 05:28:27.957774'),
(18, 'sentio', '0001_initial', '2026-01-15 05:28:28.057950'),
(19, 'sessions', '0001_initial', '2026-01-15 05:28:28.076721'),
(20, 'adminmental', '0001_initial', '2026-01-30 04:58:57.611485'),
(21, 'sentio', '0002_tblfeedback', '2026-02-05 09:12:06.538400'),
(22, 'sentio', '0003_tbldoctorreview', '2026-02-05 09:32:32.123452'),
(23, 'adminmental', '0002_tblquestions', '2026-02-16 17:36:30.064214'),
(24, 'sentio', '0004_tblprofile', '2026-02-16 18:29:52.310452'),
(25, 'sentio', '0005_tblpatientdoctor_tblresponse_tblpatienthistory_and_more', '2026-02-17 09:33:36.960312'),
(26, 'adminmental', '0003_tblquestions_option_a_score_and_more', '2026-02-18 16:52:38.566490'),
(27, 'sentio', '0006_tblassessmentresult', '2026-02-18 17:12:24.242110');

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('3upw6o2lx0bkuv7lwazw8y7xun7mpjt6', 'eyJsb2dpbl9pZCI6MSwicm9sZSI6InVzZXIiLCJlbWFpbCI6InRlc3RAZ21haWwuY29tIn0:1vsvAY:0bjGa1yggQESH3hd2H1GgLbrbVehuHD13So3DCgTALs', '2026-03-05 03:57:38.240111'),
('n3n33veem8bqvaaalgo1wdc1hk92xy2v', 'eyJsb2dpbl9pZCI6Miwicm9sZSI6ImFkbWluIiwiZW1haWwiOiJhZG1pbkBnbWFpbC5jb20ifQ:1vgagW:PthRAOBQiJxYwZSCB3BDAywbBQJIdrQpiMaF5C_j4fw', '2026-01-30 03:39:40.977197'),
('uuwr8cw0t9rewytns5cgcpxyth1976h3', 'eyJsb2dpbl9pZCI6MSwicm9sZSI6InVzZXIiLCJlbWFpbCI6InRlc3RAZ21haWwuY29tIn0:1vnvyX:Emqqa2UWbKEdLLXuAyeGqmcNGQRHIuP-vrndGg1OKe0', '2026-02-19 09:48:37.979298');

-- --------------------------------------------------------

--
-- Table structure for table `sentio_tbldoctor`
--

CREATE TABLE `sentio_tbldoctor` (
  `id` bigint(20) NOT NULL,
  `first_name` varchar(100) NOT NULL,
  `last_name` varchar(100) NOT NULL,
  `contact_no` varchar(15) NOT NULL,
  `specialization` varchar(100) NOT NULL,
  `experience` int(11) NOT NULL,
  `status` varchar(20) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `login_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sentio_tbldoctor`
--

INSERT INTO `sentio_tbldoctor` (`id`, `first_name`, `last_name`, `contact_no`, `specialization`, `experience`, `status`, `created_at`, `login_id`) VALUES
(1, 'paru', 'sf', '1234567890', 'ghghjh', 4, 'active', '2026-01-30 04:20:45.752106', 3);

-- --------------------------------------------------------

--
-- Table structure for table `sentio_tblfeedback`
--

CREATE TABLE `sentio_tblfeedback` (
  `id` bigint(20) NOT NULL,
  `full_name` varchar(100) NOT NULL,
  `email` varchar(254) NOT NULL,
  `subject` varchar(200) NOT NULL,
  `content` longtext NOT NULL,
  `date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sentio_tblfeedback`
--

INSERT INTO `sentio_tblfeedback` (`id`, `full_name`, `email`, `subject`, `content`, `date`) VALUES
(1, 'jemshiya jameel', 'jemshiyajameel4@gmail.com', '8075507112', 'qwertyuijhgfc', '2026-02-05 09:12:18.165982');

-- --------------------------------------------------------

--
-- Table structure for table `sentio_tbllogin`
--

CREATE TABLE `sentio_tbllogin` (
  `id` bigint(20) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(128) NOT NULL,
  `role` varchar(50) NOT NULL,
  `created_at` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sentio_tbllogin`
--

INSERT INTO `sentio_tbllogin` (`id`, `email`, `password`, `role`, `created_at`) VALUES
(1, 'test@gmail.com', 'qazxsw', 'user', '2026-01-15 08:53:39.685090'),
(2, 'admin@gmail.com', 'qazxsw', 'admin', '2026-01-16 09:07:14.000000'),
(3, 'doctor@gmail.com', 'qazxsw', 'doctor', '2026-01-30 04:20:45.747590');

-- --------------------------------------------------------

--
-- Table structure for table `sentio_tblpatient`
--

CREATE TABLE `sentio_tblpatient` (
  `id` bigint(20) NOT NULL,
  `first_name` varchar(100) NOT NULL,
  `last_name` varchar(100) NOT NULL,
  `contact_no` varchar(15) NOT NULL,
  `emergency_contact` varchar(15) NOT NULL,
  `age` int(11) NOT NULL,
  `gender` varchar(10) NOT NULL,
  `login_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sentio_tblpatient`
--

INSERT INTO `sentio_tblpatient` (`id`, `first_name`, `last_name`, `contact_no`, `emergency_contact`, `age`, `gender`, `login_id`) VALUES
(1, 'test', 't', '9842365473', '9645683563', 27, 'Male', 1);

-- --------------------------------------------------------

--
-- Table structure for table `sentio_tblprofile`
--

CREATE TABLE `sentio_tblprofile` (
  `profile_id` int(11) NOT NULL,
  `photo` varchar(100) DEFAULT NULL,
  `description` longtext DEFAULT NULL,
  `social_media_links` longtext DEFAULT NULL,
  `doctor_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sentio_tblprofile`
--

INSERT INTO `sentio_tblprofile` (`profile_id`, `photo`, `description`, `social_media_links`, `doctor_id`) VALUES
(1, 'doctor_photos/moon-robot.jpg', 'None', 'None', 1);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_articles`
--

CREATE TABLE `tbl_articles` (
  `article_id` int(11) NOT NULL,
  `title` varchar(255) NOT NULL,
  `content` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_articles`
--

INSERT INTO `tbl_articles` (`article_id`, `title`, `content`, `created_at`) VALUES
(1, 'dsbh', 'dmnhdscmbnhjcx66778', '2026-01-30 04:59:12.670795');

-- --------------------------------------------------------

--
-- Table structure for table `tbl_assessment_result`
--

CREATE TABLE `tbl_assessment_result` (
  `result_id` int(11) NOT NULL,
  `total_score` int(11) NOT NULL,
  `max_score` int(11) NOT NULL,
  `performance_percentage` double NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `patient_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_assessment_result`
--

INSERT INTO `tbl_assessment_result` (`result_id`, `total_score`, `max_score`, `performance_percentage`, `created_at`, `patient_id`) VALUES
(1, 130, 200, 65, '2026-02-18 17:28:56.028182', 1),
(2, 105, 200, 52.5, '2026-02-19 04:01:17.240716', 1);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_chat`
--

CREATE TABLE `tbl_chat` (
  `chat_id` int(11) NOT NULL,
  `sender` varchar(10) NOT NULL,
  `message` longtext NOT NULL,
  `time_stamp` datetime(6) NOT NULL,
  `doctor_id` bigint(20) NOT NULL,
  `patient_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_chat`
--

INSERT INTO `tbl_chat` (`chat_id`, `sender`, `message`, `time_stamp`, `doctor_id`, `patient_id`) VALUES
(1, 'Patient', 'fgdgghfd', '2026-02-17 10:24:19.941452', 1, 1),
(2, 'Patient', 'hbg', '2026-02-17 10:57:09.420186', 1, 1),
(3, 'Patient', 'hbg', '2026-02-17 10:57:39.168786', 1, 1),
(4, 'Patient', 'gdf', '2026-02-17 10:57:42.217890', 1, 1),
(5, 'Doctor', 'yuyuuy', '2026-02-18 04:55:38.350880', 1, 1),
(6, 'Doctor', 'go study ', '2026-02-18 05:20:51.493861', 1, 1),
(7, 'Patient', 'jgj', '2026-02-19 04:24:53.234726', 1, 1),
(8, 'Patient', 'GG', '2026-02-19 04:25:56.337006', 1, 1);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_doctor_review`
--

CREATE TABLE `tbl_doctor_review` (
  `review_id` int(11) NOT NULL,
  `review` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `doctor_id` bigint(20) NOT NULL,
  `patient_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_doctor_review`
--

INSERT INTO `tbl_doctor_review` (`review_id`, `review`, `created_at`, `doctor_id`, `patient_id`) VALUES
(1, 'good', '2026-02-05 10:03:55.780118', 1, 1),
(2, 'advhv,fh', '2026-02-05 10:04:05.521926', 1, 1);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_patient_doctor`
--

CREATE TABLE `tbl_patient_doctor` (
  `patient_doctor_id` int(11) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `doctor_id` bigint(20) NOT NULL,
  `patient_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_patient_doctor`
--

INSERT INTO `tbl_patient_doctor` (`patient_doctor_id`, `created_at`, `doctor_id`, `patient_id`) VALUES
(1, '2026-02-17 10:02:12.360244', 1, 1);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_patient_history`
--

CREATE TABLE `tbl_patient_history` (
  `history_id` int(11) NOT NULL,
  `date` datetime(6) NOT NULL,
  `notes` longtext DEFAULT NULL,
  `patient_doctor_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `tbl_questions`
--

CREATE TABLE `tbl_questions` (
  `question_id` int(11) NOT NULL,
  `question` longtext NOT NULL,
  `option_a` varchar(255) NOT NULL,
  `option_b` varchar(255) NOT NULL,
  `option_c` varchar(255) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `option_a_score` int(11) NOT NULL,
  `option_b_score` int(11) NOT NULL,
  `option_c_score` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_questions`
--

INSERT INTO `tbl_questions` (`question_id`, `question`, `option_a`, `option_b`, `option_c`, `created_at`, `option_a_score`, `option_b_score`, `option_c_score`) VALUES
(1, 'How often do you feel stressed or overwhelmed?\r\n\r\n', 'Rarely', 'Sometimes', 'Often', '2026-02-16 17:55:22.414048', 10, 5, 0),
(2, 'How well do you sleep at night?', 'I sleep well most nights', 'My sleep is sometimes disturbed', 'I struggle to sleep almost every night', '2026-02-16 23:28:08.000000', 10, 5, 0),
(3, 'How often do you feel anxious or worried?', 'Rarely', 'Sometimes', 'Frequently', '2026-02-16 23:28:08.000000', 10, 5, 0),
(4, 'How often do you feel sad or down?', 'Rarely', 'Sometimes', 'Most of the time', '2026-02-16 23:28:08.000000', 10, 5, 0),
(5, 'Do you feel motivated to do daily tasks?', 'Yes, usually', 'Sometimes', 'Rarely', '2026-02-16 23:28:08.000000', 10, 5, 0),
(6, 'How often do you lose interest in things you used to enjoy?', 'Rarely', 'Sometimes', 'Often', '2026-02-16 23:28:08.000000', 10, 5, 0),
(7, 'How often do you feel tired even after resting?', 'Rarely', 'Sometimes', 'Almost always', '2026-02-16 23:28:08.000000', 10, 5, 0),
(8, 'How often do you feel lonely?', 'Rarely', 'Sometimes', 'Often', '2026-02-16 23:28:08.000000', 10, 5, 0),
(9, 'How comfortable are you talking about your feelings?', 'Comfortable', 'Somewhat comfortable', 'Not comfortable at all', '2026-02-16 23:28:08.000000', 10, 5, 0),
(10, 'How often do you feel irritated or angry easily?', 'Rarely', 'Sometimes', 'Often', '2026-02-16 23:28:08.000000', 10, 5, 0),
(11, 'How often do you struggle to focus or concentrate?', 'Rarely', 'Sometimes', 'Often', '2026-02-16 23:28:08.000000', 10, 5, 0),
(12, 'How often do you feel nervous in social situations?', 'Rarely', 'Sometimes', 'Often', '2026-02-16 23:28:08.000000', 10, 5, 0),
(13, 'How often do you feel confident about yourself?', 'Often', 'Sometimes', 'Rarely', '2026-02-16 23:28:08.000000', 10, 5, 0),
(14, 'How often do you feel hopeless about the future?', 'Rarely', 'Sometimes', 'Often', '2026-02-16 23:28:08.000000', 10, 5, 0),
(15, 'How often do you experience mood swings?', 'Rarely', 'Sometimes', 'Often', '2026-02-16 23:28:08.000000', 10, 5, 0),
(16, 'How often do you feel pressure from studies/work?', 'Rarely', 'Sometimes', 'Often', '2026-02-16 23:28:08.000000', 10, 5, 0),
(17, 'How often do you avoid social interaction?', 'Rarely', 'Sometimes', 'Often', '2026-02-16 23:28:08.000000', 10, 5, 0),
(18, 'How often do you feel like you are not good enough?', 'Rarely', 'Sometimes', 'Often', '2026-02-16 23:28:08.000000', 10, 5, 0),
(19, 'When something bad happens, how do you react?', 'I handle it calmly', 'I feel upset but recover', 'I feel overwhelmed for a long time', '2026-02-16 23:28:08.000000', 10, 5, 0),
(20, 'How often do you feel mentally exhausted?', 'Rarely', 'Sometimes', 'Very often', '2026-02-16 23:28:08.000000', 10, 5, 0);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_response`
--

CREATE TABLE `tbl_response` (
  `response_id` int(11) NOT NULL,
  `option` varchar(255) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `patient_id` bigint(20) NOT NULL,
  `question_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_response`
--

INSERT INTO `tbl_response` (`response_id`, `option`, `created_at`, `patient_id`, `question_id`) VALUES
(21, 'option_b', '2026-02-19 04:01:17.193342', 1, 1),
(22, 'option_c', '2026-02-19 04:01:17.209100', 1, 2),
(23, 'option_b', '2026-02-19 04:01:17.209100', 1, 3),
(24, 'option_b', '2026-02-19 04:01:17.209100', 1, 4),
(25, 'option_c', '2026-02-19 04:01:17.209100', 1, 5),
(26, 'option_c', '2026-02-19 04:01:17.209100', 1, 6),
(27, 'option_b', '2026-02-19 04:01:17.209100', 1, 7),
(28, 'option_b', '2026-02-19 04:01:17.209100', 1, 8),
(29, 'option_c', '2026-02-19 04:01:17.224777', 1, 9),
(30, 'option_a', '2026-02-19 04:01:17.224777', 1, 10),
(31, 'option_a', '2026-02-19 04:01:17.227422', 1, 11),
(32, 'option_a', '2026-02-19 04:01:17.227422', 1, 12),
(33, 'option_a', '2026-02-19 04:01:17.227422', 1, 13),
(34, 'option_b', '2026-02-19 04:01:17.227422', 1, 14),
(35, 'option_c', '2026-02-19 04:01:17.227422', 1, 15),
(36, 'option_a', '2026-02-19 04:01:17.227422', 1, 16),
(37, 'option_a', '2026-02-19 04:01:17.227422', 1, 17),
(38, 'option_b', '2026-02-19 04:01:17.240716', 1, 18),
(39, 'option_b', '2026-02-19 04:01:17.240716', 1, 19),
(40, 'option_b', '2026-02-19 04:01:17.240716', 1, 20);

-- --------------------------------------------------------

--
-- Table structure for table `tbl_videos`
--

CREATE TABLE `tbl_videos` (
  `video_id` int(11) NOT NULL,
  `title` varchar(255) NOT NULL,
  `video_file` varchar(100) NOT NULL,
  `description` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbl_videos`
--

INSERT INTO `tbl_videos` (`video_id`, `title`, `video_file`, `description`, `created_at`) VALUES
(1, 'jhjhvds', 'videos/8449-209292163_small.mp4', 'jdsfjsd c xxcccx', '2026-01-30 05:01:59.140115');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indexes for table `auth_user`
--
ALTER TABLE `auth_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  ADD KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`);

--
-- Indexes for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  ADD KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`);

--
-- Indexes for table `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indexes for table `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Indexes for table `sentio_tbldoctor`
--
ALTER TABLE `sentio_tbldoctor`
  ADD PRIMARY KEY (`id`),
  ADD KEY `sentio_tbldoctor_login_id_cd883307_fk_sentio_tbllogin_id` (`login_id`);

--
-- Indexes for table `sentio_tblfeedback`
--
ALTER TABLE `sentio_tblfeedback`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `sentio_tbllogin`
--
ALTER TABLE `sentio_tbllogin`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- Indexes for table `sentio_tblpatient`
--
ALTER TABLE `sentio_tblpatient`
  ADD PRIMARY KEY (`id`),
  ADD KEY `sentio_tblpatient_login_id_359f6c4b_fk_sentio_tbllogin_id` (`login_id`);

--
-- Indexes for table `sentio_tblprofile`
--
ALTER TABLE `sentio_tblprofile`
  ADD PRIMARY KEY (`profile_id`),
  ADD UNIQUE KEY `doctor_id` (`doctor_id`);

--
-- Indexes for table `tbl_articles`
--
ALTER TABLE `tbl_articles`
  ADD PRIMARY KEY (`article_id`);

--
-- Indexes for table `tbl_assessment_result`
--
ALTER TABLE `tbl_assessment_result`
  ADD PRIMARY KEY (`result_id`),
  ADD KEY `tbl_assessment_resul_patient_id_458d91ad_fk_sentio_tb` (`patient_id`);

--
-- Indexes for table `tbl_chat`
--
ALTER TABLE `tbl_chat`
  ADD PRIMARY KEY (`chat_id`),
  ADD KEY `tbl_chat_doctor_id_af1f6179_fk_sentio_tbldoctor_id` (`doctor_id`),
  ADD KEY `tbl_chat_patient_id_407ec17e_fk_sentio_tblpatient_id` (`patient_id`);

--
-- Indexes for table `tbl_doctor_review`
--
ALTER TABLE `tbl_doctor_review`
  ADD PRIMARY KEY (`review_id`),
  ADD KEY `tbl_doctor_review_doctor_id_2527fd82_fk_sentio_tbldoctor_id` (`doctor_id`),
  ADD KEY `tbl_doctor_review_patient_id_a8f8c814_fk_sentio_tblpatient_id` (`patient_id`);

--
-- Indexes for table `tbl_patient_doctor`
--
ALTER TABLE `tbl_patient_doctor`
  ADD PRIMARY KEY (`patient_doctor_id`),
  ADD UNIQUE KEY `tbl_patient_doctor_patient_id_doctor_id_9dfaeee1_uniq` (`patient_id`,`doctor_id`),
  ADD KEY `tbl_patient_doctor_doctor_id_badca8d8_fk_sentio_tbldoctor_id` (`doctor_id`);

--
-- Indexes for table `tbl_patient_history`
--
ALTER TABLE `tbl_patient_history`
  ADD PRIMARY KEY (`history_id`),
  ADD KEY `tbl_patient_history_patient_doctor_id_770ec1d4_fk_tbl_patie` (`patient_doctor_id`);

--
-- Indexes for table `tbl_questions`
--
ALTER TABLE `tbl_questions`
  ADD PRIMARY KEY (`question_id`);

--
-- Indexes for table `tbl_response`
--
ALTER TABLE `tbl_response`
  ADD PRIMARY KEY (`response_id`),
  ADD KEY `tbl_response_patient_id_b2b35b00_fk_sentio_tblpatient_id` (`patient_id`),
  ADD KEY `tbl_response_question_id_582e2d3a_fk_tbl_questions_question_id` (`question_id`);

--
-- Indexes for table `tbl_videos`
--
ALTER TABLE `tbl_videos`
  ADD PRIMARY KEY (`video_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=81;

--
-- AUTO_INCREMENT for table `auth_user`
--
ALTER TABLE `auth_user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT for table `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=28;

--
-- AUTO_INCREMENT for table `sentio_tbldoctor`
--
ALTER TABLE `sentio_tbldoctor`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `sentio_tblfeedback`
--
ALTER TABLE `sentio_tblfeedback`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `sentio_tbllogin`
--
ALTER TABLE `sentio_tbllogin`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `sentio_tblpatient`
--
ALTER TABLE `sentio_tblpatient`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `sentio_tblprofile`
--
ALTER TABLE `sentio_tblprofile`
  MODIFY `profile_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `tbl_articles`
--
ALTER TABLE `tbl_articles`
  MODIFY `article_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `tbl_assessment_result`
--
ALTER TABLE `tbl_assessment_result`
  MODIFY `result_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `tbl_chat`
--
ALTER TABLE `tbl_chat`
  MODIFY `chat_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `tbl_doctor_review`
--
ALTER TABLE `tbl_doctor_review`
  MODIFY `review_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `tbl_patient_doctor`
--
ALTER TABLE `tbl_patient_doctor`
  MODIFY `patient_doctor_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `tbl_patient_history`
--
ALTER TABLE `tbl_patient_history`
  MODIFY `history_id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `tbl_questions`
--
ALTER TABLE `tbl_questions`
  MODIFY `question_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT for table `tbl_response`
--
ALTER TABLE `tbl_response`
  MODIFY `response_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=41;

--
-- AUTO_INCREMENT for table `tbl_videos`
--
ALTER TABLE `tbl_videos`
  MODIFY `video_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Constraints for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Constraints for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `sentio_tbldoctor`
--
ALTER TABLE `sentio_tbldoctor`
  ADD CONSTRAINT `sentio_tbldoctor_login_id_cd883307_fk_sentio_tbllogin_id` FOREIGN KEY (`login_id`) REFERENCES `sentio_tbllogin` (`id`);

--
-- Constraints for table `sentio_tblpatient`
--
ALTER TABLE `sentio_tblpatient`
  ADD CONSTRAINT `sentio_tblpatient_login_id_359f6c4b_fk_sentio_tbllogin_id` FOREIGN KEY (`login_id`) REFERENCES `sentio_tbllogin` (`id`);

--
-- Constraints for table `sentio_tblprofile`
--
ALTER TABLE `sentio_tblprofile`
  ADD CONSTRAINT `sentio_tblprofile_doctor_id_00e8dbbf_fk_sentio_tbldoctor_id` FOREIGN KEY (`doctor_id`) REFERENCES `sentio_tbldoctor` (`id`);

--
-- Constraints for table `tbl_assessment_result`
--
ALTER TABLE `tbl_assessment_result`
  ADD CONSTRAINT `tbl_assessment_resul_patient_id_458d91ad_fk_sentio_tb` FOREIGN KEY (`patient_id`) REFERENCES `sentio_tblpatient` (`id`);

--
-- Constraints for table `tbl_chat`
--
ALTER TABLE `tbl_chat`
  ADD CONSTRAINT `tbl_chat_doctor_id_af1f6179_fk_sentio_tbldoctor_id` FOREIGN KEY (`doctor_id`) REFERENCES `sentio_tbldoctor` (`id`),
  ADD CONSTRAINT `tbl_chat_patient_id_407ec17e_fk_sentio_tblpatient_id` FOREIGN KEY (`patient_id`) REFERENCES `sentio_tblpatient` (`id`);

--
-- Constraints for table `tbl_doctor_review`
--
ALTER TABLE `tbl_doctor_review`
  ADD CONSTRAINT `tbl_doctor_review_doctor_id_2527fd82_fk_sentio_tbldoctor_id` FOREIGN KEY (`doctor_id`) REFERENCES `sentio_tbldoctor` (`id`),
  ADD CONSTRAINT `tbl_doctor_review_patient_id_a8f8c814_fk_sentio_tblpatient_id` FOREIGN KEY (`patient_id`) REFERENCES `sentio_tblpatient` (`id`);

--
-- Constraints for table `tbl_patient_doctor`
--
ALTER TABLE `tbl_patient_doctor`
  ADD CONSTRAINT `tbl_patient_doctor_doctor_id_badca8d8_fk_sentio_tbldoctor_id` FOREIGN KEY (`doctor_id`) REFERENCES `sentio_tbldoctor` (`id`),
  ADD CONSTRAINT `tbl_patient_doctor_patient_id_76f4fba7_fk_sentio_tblpatient_id` FOREIGN KEY (`patient_id`) REFERENCES `sentio_tblpatient` (`id`);

--
-- Constraints for table `tbl_patient_history`
--
ALTER TABLE `tbl_patient_history`
  ADD CONSTRAINT `tbl_patient_history_patient_doctor_id_770ec1d4_fk_tbl_patie` FOREIGN KEY (`patient_doctor_id`) REFERENCES `tbl_patient_doctor` (`patient_doctor_id`);

--
-- Constraints for table `tbl_response`
--
ALTER TABLE `tbl_response`
  ADD CONSTRAINT `tbl_response_patient_id_b2b35b00_fk_sentio_tblpatient_id` FOREIGN KEY (`patient_id`) REFERENCES `sentio_tblpatient` (`id`),
  ADD CONSTRAINT `tbl_response_question_id_582e2d3a_fk_tbl_questions_question_id` FOREIGN KEY (`question_id`) REFERENCES `tbl_questions` (`question_id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
