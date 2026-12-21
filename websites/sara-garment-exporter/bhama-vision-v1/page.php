<?php
/**
 * Default page template.
 *
 * @package Bhama_Vision
 */

get_header();

while ( have_posts() ) :
	the_post();
	bv_page_header( get_the_title(), has_excerpt() ? get_the_excerpt() : '', has_post_thumbnail() ? get_the_post_thumbnail_url( null, 'full' ) : '' );
	?>
	<main id="primary" class="bv-main bv-section">
		<div class="bv-container bv-container--narrow">
			<article id="post-<?php the_ID(); ?>" <?php post_class(); ?>>
				<div class="entry-content">
					<?php
					the_content();
					wp_link_pages(
						array(
							'before' => '<nav class="page-links">' . esc_html__( 'Pages:', 'bhama-vision' ),
							'after'  => '</nav>',
						)
					);
					?>
				</div>
			</article>
			<?php
			if ( comments_open() || get_comments_number() ) {
				comments_template();
			}
			?>
		</div>
	</main>
	<?php
endwhile;

get_footer();
