<?php
/**
 * Home: featured products.
 *
 * @package Bhama_Vision
 */

if ( ! bv_opt( 'prod_enable' ) ) {
	bv_section_placeholder( 'products' );
	return;
}

$bv_args = array(
	'post_type'           => 'bv_product',
	'posts_per_page'      => max( 1, (int) bv_opt( 'prod_count' ) ),
	'ignore_sticky_posts' => true,
	'no_found_rows'       => true,
);
if ( 'featured' === bv_opt( 'prod_source' ) ) {
	$bv_args['meta_key']   = '_bv_featured'; // phpcs:ignore WordPress.DB.SlowDBQuery.slow_db_query_meta_key
	$bv_args['meta_value'] = '1'; // phpcs:ignore WordPress.DB.SlowDBQuery.slow_db_query_meta_value
	$bv_args['orderby']    = array( 'menu_order' => 'ASC', 'date' => 'DESC' );
}
$bv_query = new WP_Query( $bv_args );

// Fall back to latest products when nothing is marked featured.
if ( ! $bv_query->have_posts() && 'featured' === bv_opt( 'prod_source' ) ) {
	unset( $bv_args['meta_key'], $bv_args['meta_value'] );
	$bv_query = new WP_Query( $bv_args );
}

if ( ! $bv_query->have_posts() ) {
	if ( current_user_can( 'edit_posts' ) ) {
		echo '<section id="products" class="bv-section"><div class="bv-container"><p class="bv-admin-hint">' . esc_html__( 'Admin tip: add products under Products > Add Product to show them here.', 'bhama-vision' ) . '</p></div></section>';
	} else {
		bv_section_placeholder( 'products' );
	}
	return;
}
?>
<section id="products" class="bv-section bv-products">
	<div class="bv-container">
		<div class="bv-heading-row">
			<?php bv_section_heading( bv_opt( 'prod_eyebrow' ), bv_opt( 'prod_title' ), bv_opt( 'prod_text' ), 'left' ); ?>
			<a class="bv-btn bv-btn--outline" href="<?php echo esc_url( get_post_type_archive_link( 'bv_product' ) ); ?>"><?php esc_html_e( 'View all products', 'bhama-vision' ); ?> <?php bv_the_icon( 'arrow', 18 ); ?></a>
		</div>
		<div class="bv-product-grid">
			<?php
			while ( $bv_query->have_posts() ) {
				$bv_query->the_post();
				get_template_part( 'template-parts/product-card' );
			}
			wp_reset_postdata();
			?>
		</div>
	</div>
</section>
