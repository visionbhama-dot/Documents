<?php
/**
 * Home: product collections grid.
 *
 * @package Bhama_Vision
 */

if ( ! bv_opt( 'cats_enable' ) ) {
	bv_section_placeholder( 'collections' );
	return;
}

$bv_terms = get_terms(
	array(
		'taxonomy'   => 'bv_product_cat',
		'hide_empty' => false,
		'parent'     => 0,
	)
);
if ( ! is_wp_error( $bv_terms ) && $bv_terms ) {
	// Demo collections carry an order value; others follow alphabetically.
	usort(
		$bv_terms,
		function ( $a, $b ) {
			$oa = get_term_meta( $a->term_id, '_bv_order', true );
			$ob = get_term_meta( $b->term_id, '_bv_order', true );
			$oa = '' === $oa ? 999 : (int) $oa;
			$ob = '' === $ob ? 999 : (int) $ob;
			return $oa === $ob ? strcasecmp( $a->name, $b->name ) : $oa - $ob;
		}
	);
	$bv_terms = array_slice( $bv_terms, 0, max( 1, (int) bv_opt( 'cats_count' ) ) );
}

if ( is_wp_error( $bv_terms ) || ! $bv_terms ) {
	if ( current_user_can( 'edit_theme_options' ) ) {
		echo '<section id="collections" class="bv-section"><div class="bv-container"><p class="bv-admin-hint">' . esc_html__( 'Admin tip: add collections under Products > Collections (or import the demo content from Appearance > Bhama Vision Setup) to show them here.', 'bhama-vision' ) . '</p></div></section>';
	} else {
		bv_section_placeholder( 'collections' );
	}
	return;
}
?>
<section id="collections" class="bv-section bv-section--light bv-collections">
	<div class="bv-container">
		<?php bv_section_heading( bv_opt( 'cats_eyebrow' ), bv_opt( 'cats_title' ), bv_opt( 'cats_text' ) ); ?>
		<div class="bv-collections__grid bv-collections__grid--<?php echo (int) min( 6, count( $bv_terms ) ); ?>">
			<?php foreach ( $bv_terms as $bv_term ) : ?>
				<a class="bv-collection bv-reveal" href="<?php echo esc_url( get_term_link( $bv_term ) ); ?>">
					<img src="<?php echo esc_url( bv_term_image( $bv_term ) ); ?>" alt="<?php echo esc_attr( $bv_term->name ); ?>" loading="lazy" decoding="async">
					<span class="bv-collection__body">
						<span class="bv-collection__count">
							<?php
							/* translators: %d: number of products. */
							echo esc_html( sprintf( _n( '%d style', '%d styles', $bv_term->count, 'bhama-vision' ), $bv_term->count ) );
							?>
						</span>
						<span class="bv-collection__name"><?php echo esc_html( $bv_term->name ); ?></span>
						<span class="bv-collection__link"><?php esc_html_e( 'Explore', 'bhama-vision' ); ?> <?php bv_the_icon( 'arrow', 16 ); ?></span>
					</span>
				</a>
			<?php endforeach; ?>
		</div>
	</div>
</section>
