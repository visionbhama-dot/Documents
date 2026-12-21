<?php
/**
 * Template Name: About Us
 *
 * Page content, then the About, Statistics, Why Choose Us, Process and
 * Testimonials sections (edited in Appearance > Customize).
 *
 * @package Bhama_Vision
 */

get_header();

while ( have_posts() ) :
	the_post();
	bv_page_header( get_the_title(), has_excerpt() ? get_the_excerpt() : '', has_post_thumbnail() ? get_the_post_thumbnail_url( null, 'full' ) : bv_demo_img( 'showroom.jpg' ) );
	?>
	<main id="primary" class="bv-main">
		<?php get_template_part( 'template-parts/home/about' ); ?>
		<?php if ( '' !== trim( get_the_content() ) ) : ?>
			<section class="bv-section bv-section--light">
				<div class="bv-container bv-container--narrow entry-content">
					<?php the_content(); ?>
				</div>
			</section>
		<?php endif; ?>
		<?php
		get_template_part( 'template-parts/home/stats' );
		get_template_part( 'template-parts/home/why' );
		get_template_part( 'template-parts/home/process' );
		get_template_part( 'template-parts/home/testimonials' );
		get_template_part( 'template-parts/home/cta' );
		?>
	</main>
	<?php
endwhile;

get_footer();
