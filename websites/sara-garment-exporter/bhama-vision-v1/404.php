<?php
/**
 * 404 page.
 *
 * @package Bhama_Vision
 */

get_header();
bv_page_header( __( 'Page not found', 'bhama-vision' ) );
?>
<main id="primary" class="bv-main bv-section">
	<div class="bv-container bv-container--narrow bv-empty">
		<span class="bv-404">404</span>
		<h2><?php esc_html_e( 'This page could not be found', 'bhama-vision' ); ?></h2>
		<p><?php esc_html_e( 'The page may have moved. Try searching, or go back to the homepage.', 'bhama-vision' ); ?></p>
		<?php get_search_form(); ?>
		<p style="margin-top:24px">
			<a class="bv-btn bv-btn--primary" href="<?php echo esc_url( home_url( '/' ) ); ?>"><?php esc_html_e( 'Back to Home', 'bhama-vision' ); ?></a>
			<a class="bv-btn bv-btn--outline" href="<?php echo esc_url( get_post_type_archive_link( 'bv_product' ) ); ?>"><?php esc_html_e( 'Browse Products', 'bhama-vision' ); ?></a>
		</p>
	</div>
</main>
<?php
get_footer();
