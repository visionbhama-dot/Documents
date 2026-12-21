<?php
/**
 * Search form.
 *
 * @package Bhama_Vision
 */

$bv_id = wp_unique_id( 'bv-search-' );
?>
<form role="search" method="get" class="bv-searchform" action="<?php echo esc_url( home_url( '/' ) ); ?>">
	<label class="screen-reader-text" for="<?php echo esc_attr( $bv_id ); ?>"><?php esc_html_e( 'Search for:', 'bhama-vision' ); ?></label>
	<input type="search" id="<?php echo esc_attr( $bv_id ); ?>" class="bv-searchform__input" placeholder="<?php esc_attr_e( 'Search products, collections, articles…', 'bhama-vision' ); ?>" value="<?php echo get_search_query(); ?>" name="s">
	<button type="submit" class="bv-searchform__btn" aria-label="<?php esc_attr_e( 'Search', 'bhama-vision' ); ?>"><?php bv_the_icon( 'search', 20 ); ?></button>
</form>
