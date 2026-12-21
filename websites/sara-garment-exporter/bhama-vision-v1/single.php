<?php
/**
 * Single blog post.
 *
 * @package Bhama_Vision
 */

get_header();

while ( have_posts() ) :
	the_post();
	$bv_cats = get_the_category();
	bv_page_header(
		get_the_title(),
		esc_html( get_the_date() ) . ( $bv_cats ? ' · ' . esc_html( $bv_cats[0]->name ) : '' ),
		has_post_thumbnail() ? get_the_post_thumbnail_url( null, 'full' ) : ''
	);
	?>
	<main id="primary" class="bv-main bv-section">
		<div class="bv-container bv-layout">
			<article id="post-<?php the_ID(); ?>" <?php post_class( 'bv-layout__main bv-article' ); ?>>
				<?php if ( has_post_thumbnail() ) : ?>
					<figure class="bv-article__image"><?php the_post_thumbnail( 'bv-wide' ); ?></figure>
				<?php endif; ?>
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
				<footer class="bv-article__footer">
					<?php the_tags( '<div class="bv-tags">', '', '</div>' ); ?>
					<?php
					the_post_navigation(
						array(
							'prev_text' => '<span class="nav-label">' . esc_html__( 'Previous', 'bhama-vision' ) . '</span> %title',
							'next_text' => '<span class="nav-label">' . esc_html__( 'Next', 'bhama-vision' ) . '</span> %title',
						)
					);
					?>
				</footer>
				<?php
				if ( comments_open() || get_comments_number() ) {
					comments_template();
				}
				?>
			</article>
			<?php get_sidebar(); ?>
		</div>
	</main>
	<?php
endwhile;

get_footer();
