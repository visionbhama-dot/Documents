<?php
/**
 * Blog index and fallback template.
 *
 * @package Bhama_Vision
 */

get_header();

if ( is_home() && get_option( 'page_for_posts' ) ) {
	$bv_page_id = (int) get_option( 'page_for_posts' );
	bv_page_header( get_the_title( $bv_page_id ), __( 'News, guides and insights from the world of garments and textiles.', 'bhama-vision' ), get_the_post_thumbnail_url( $bv_page_id, 'full' ) );
} elseif ( is_archive() ) {
	bv_page_header( get_the_archive_title(), wp_strip_all_tags( get_the_archive_description() ) );
} elseif ( is_search() ) {
	/* translators: %s: search query. */
	bv_page_header( sprintf( __( 'Search results for “%s”', 'bhama-vision' ), esc_html( get_search_query() ) ) );
} else {
	bv_page_header( __( 'Blog', 'bhama-vision' ) );
}
?>
<main id="primary" class="bv-main bv-section">
	<div class="bv-container bv-layout">
		<div class="bv-layout__main">
			<?php if ( have_posts() ) : ?>
				<div class="bv-post-grid bv-post-grid--2">
					<?php
					while ( have_posts() ) {
						the_post();
						if ( 'bv_product' === get_post_type() ) {
							get_template_part( 'template-parts/product-card' );
						} else {
							get_template_part( 'template-parts/content', 'card' );
						}
					}
					?>
				</div>
				<?php
				the_posts_pagination(
					array(
						'mid_size'  => 1,
						'prev_text' => bv_icon( 'chevron-l', 16 ) . '<span class="screen-reader-text">' . __( 'Previous', 'bhama-vision' ) . '</span>',
						'next_text' => '<span class="screen-reader-text">' . __( 'Next', 'bhama-vision' ) . '</span>' . bv_icon( 'chevron-r', 16 ),
					)
				);
				?>
			<?php else : ?>
				<div class="bv-empty">
					<h2><?php esc_html_e( 'Nothing found', 'bhama-vision' ); ?></h2>
					<p><?php esc_html_e( 'Try a different search, or browse our products.', 'bhama-vision' ); ?></p>
					<?php get_search_form(); ?>
				</div>
			<?php endif; ?>
		</div>
		<?php get_sidebar(); ?>
	</div>
</main>
<?php
get_footer();
