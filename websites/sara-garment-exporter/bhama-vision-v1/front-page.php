<?php
/**
 * Front page: Customizer-driven sections.
 * Content written in the "Home" page editor appears after the About section.
 *
 * @package Bhama_Vision
 */

get_header();
?>
<main id="primary" class="bv-main bv-main--home">
	<?php
	get_template_part( 'template-parts/home/hero' );
	get_template_part( 'template-parts/home/highlights' );
	get_template_part( 'template-parts/home/about' );

	if ( 'page' === get_option( 'show_on_front' ) ) {
		while ( have_posts() ) {
			the_post();
			if ( '' !== trim( get_the_content() ) ) {
				echo '<section class="bv-section bv-home-content"><div class="bv-container entry-content">';
				the_content();
				echo '</div></section>';
			}
		}
	}

	get_template_part( 'template-parts/home/collections' );
	get_template_part( 'template-parts/home/products' );
	get_template_part( 'template-parts/home/stats' );
	get_template_part( 'template-parts/home/why' );
	get_template_part( 'template-parts/home/process' );
	get_template_part( 'template-parts/home/gallery' );
	get_template_part( 'template-parts/home/testimonials' );
	get_template_part( 'template-parts/home/cta' );
	get_template_part( 'template-parts/home/blog' );
	get_template_part( 'template-parts/home/contact' );
	?>
</main>
<?php
get_footer();
