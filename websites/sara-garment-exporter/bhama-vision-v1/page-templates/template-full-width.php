<?php
/**
 * Template Name: Full Width (no banner)
 * Template Post Type: page, post
 *
 * Edge-to-edge canvas for pages built with blocks.
 *
 * @package Bhama_Vision
 */

get_header();
?>
<main id="primary" class="bv-main bv-main--full">
	<?php
	while ( have_posts() ) :
		the_post();
		?>
		<article id="post-<?php the_ID(); ?>" <?php post_class(); ?>>
			<div class="entry-content entry-content--full">
				<?php the_content(); ?>
			</div>
		</article>
	<?php endwhile; ?>
</main>
<?php
get_footer();
