<?php
/**
 * Home: contact details, enquiry form and map (also used on the Contact template).
 *
 * @package Bhama_Vision
 */

if ( ! bv_opt( 'contact_enable' ) && ! is_page_template( 'page-templates/template-contact.php' ) ) {
	bv_section_placeholder( 'contact' );
	return;
}
get_template_part( 'template-parts/contact-block' );
