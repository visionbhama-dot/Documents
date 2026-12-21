<?php
/**
 * Template Name: Contact Us
 *
 * Page content, contact details, enquiry form and map.
 *
 * @package Bhama_Vision
 */

get_header();

while ( have_posts() ) :
	the_post();
	bv_page_header( get_the_title(), has_excerpt() ? get_the_excerpt() : wp_strip_all_tags( get_the_content() ), has_post_thumbnail() ? get_the_post_thumbnail_url( null, 'full' ) : bv_demo_img( 'showroom.jpg' ) );
	?>
	<main id="primary" class="bv-main">
		<?php get_template_part( 'template-parts/contact-block' ); ?>
	</main>
	<?php
endwhile;

get_footer();
