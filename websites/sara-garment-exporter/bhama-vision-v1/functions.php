<?php
/**
 * Bhama Vision V1 functions and definitions.
 *
 * @package Bhama_Vision
 */

defined( 'ABSPATH' ) || exit;

define( 'BV_VERSION', '1.0.0' );
define( 'BV_DIR', get_template_directory() );
define( 'BV_URI', get_template_directory_uri() );

require BV_DIR . '/inc/helpers.php';
require BV_DIR . '/inc/icons.php';
require BV_DIR . '/inc/setup.php';
require BV_DIR . '/inc/post-types.php';
require BV_DIR . '/inc/meta-boxes.php';
require BV_DIR . '/inc/customizer.php';
require BV_DIR . '/inc/enquiry.php';
require BV_DIR . '/inc/schema.php';
require BV_DIR . '/inc/demo-import.php';
require BV_DIR . '/inc/admin-page.php';
