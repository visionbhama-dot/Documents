<?php
/**
 * Products catalogue (all products and single collections).
 *
 * @package Bhama_Vision
 */

get_header();

$bv_current = is_tax( 'bv_product_cat' ) ? get_queried_object() : null;
$bv_banner  = $bv_current ? bv_term_image( $bv_current, 'full' ) : bv_demo_img( 'g-rack-earth.jpg' );
$bv_sub     = $bv_current ? wp_strip_all_tags( term_description( $bv_current ) ) : __( 'Explore our range of Indian ethnic wear and contemporary garments. Every style is available for bulk and private label orders.', 'bhama-vision' );

bv_page_header( $bv_current ? single_term_title( '', false ) : __( 'Our Products', 'bhama-vision' ), $bv_sub, $bv_banner );

$bv_terms = get_terms(
	array(
		'taxonomy'   => 'bv_product_cat',
		'hide_empty' => true,
	)
);
?>
<main id="primary" class="bv-main bv-section">
	<div class="bv-container">
		<?php if ( ! is_wp_error( $bv_terms ) && $bv_terms ) : ?>
			<nav class="bv-filter" aria-label="<?php esc_attr_e( 'Collections', 'bhama-vision' ); ?>">
				<a class="bv-filter__item<?php echo $bv_current ? '' : ' is-active'; ?>" href="<?php echo esc_url( get_post_type_archive_link( 'bv_product' ) ); ?>"><?php esc_html_e( 'All', 'bhama-vision' ); ?></a>
				<?php foreach ( $bv_terms as $bv_term ) : ?>
					<a class="bv-filter__item<?php echo ( $bv_current && $bv_current->term_id === $bv_term->term_id ) ? ' is-active' : ''; ?>" href="<?php echo esc_url( get_term_link( $bv_term ) ); ?>"><?php echo esc_html( $bv_term->name ); ?> <span><?php echo (int) $bv_term->count; ?></span></a>
				<?php endforeach; ?>
			</nav>
		<?php endif; ?>

		<?php if ( have_posts() ) : ?>
			<div class="bv-product-grid">
				<?php
				while ( have_posts() ) {
					the_post();
					get_template_part( 'template-parts/product-card' );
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
				<h2><?php esc_html_e( 'New styles coming soon', 'bhama-vision' ); ?></h2>
				<p><?php esc_html_e( 'Contact us for our latest catalogue and price list.', 'bhama-vision' ); ?></p>
				<a class="bv-btn bv-btn--primary" href="#enquiry"><?php esc_html_e( 'Request Catalogue', 'bhama-vision' ); ?></a>
			</div>
		<?php endif; ?>
	</div>
</main>

<section class="bv-cta bv-cta--compact" style="background-image:url('<?php echo esc_url( bv_opt( 'cta_image' ) ); ?>')">
	<div class="bv-container bv-cta__inner">
		<div>
			<h2 class="bv-cta__title"><?php esc_html_e( "Can't find what you need?", 'bhama-vision' ); ?></h2>
			<p class="bv-cta__text"><?php esc_html_e( 'We develop custom designs to your brief. Share your idea and we will send samples and pricing.', 'bhama-vision' ); ?></p>
		</div>
		<div class="bv-cta__buttons">
			<a class="bv-btn bv-btn--accent" href="#enquiry"><?php esc_html_e( 'Request a Quote', 'bhama-vision' ); ?></a>
		</div>
	</div>
</section>
<?php
get_footer();
