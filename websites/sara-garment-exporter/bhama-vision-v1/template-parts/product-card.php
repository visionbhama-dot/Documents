<?php
/**
 * Product card (used in loops).
 *
 * @package Bhama_Vision
 */

$bv_terms = get_the_terms( get_the_ID(), 'bv_product_cat' );
$bv_term  = ( $bv_terms && ! is_wp_error( $bv_terms ) ) ? $bv_terms[0] : null;
?>
<article <?php post_class( 'bv-product-card bv-reveal' ); ?>>
	<a class="bv-product-card__media" href="<?php the_permalink(); ?>" tabindex="-1" aria-hidden="true">
		<?php if ( has_post_thumbnail() ) : ?>
			<?php the_post_thumbnail( 'bv-card', array( 'loading' => 'lazy', 'alt' => the_title_attribute( array( 'echo' => false ) ) ) ); ?>
		<?php else : ?>
			<img src="<?php echo esc_url( bv_demo_img( 'g-rack-neutral.jpg' ) ); ?>" alt="" loading="lazy">
		<?php endif; ?>
		<?php if ( bv_product_meta( 'featured' ) ) : ?>
			<span class="bv-badge"><?php esc_html_e( 'Featured', 'bhama-vision' ); ?></span>
		<?php endif; ?>
		<span class="bv-product-card__view"><?php esc_html_e( 'View details', 'bhama-vision' ); ?></span>
	</a>
	<div class="bv-product-card__body">
		<?php if ( $bv_term ) : ?>
			<span class="bv-product-card__cat"><?php echo esc_html( $bv_term->name ); ?></span>
		<?php endif; ?>
		<h3 class="bv-product-card__title"><a href="<?php the_permalink(); ?>"><?php the_title(); ?></a></h3>
		<?php if ( bv_product_meta( 'fabric' ) ) : ?>
			<p class="bv-product-card__meta"><?php echo esc_html( bv_product_meta( 'fabric' ) ); ?></p>
		<?php endif; ?>
		<div class="bv-product-card__foot">
			<span class="bv-product-card__price"><?php echo esc_html( bv_product_meta( 'price' ) ? bv_product_meta( 'price' ) : __( 'Price on request', 'bhama-vision' ) ); ?></span>
			<a class="bv-product-card__enquire" href="<?php the_permalink(); ?>#enquiry"><?php esc_html_e( 'Enquire', 'bhama-vision' ); ?> <?php bv_the_icon( 'arrow', 14 ); ?></a>
		</div>
	</div>
</article>
