<?php
/**
 * Home: image gallery with lightbox.
 *
 * @package Bhama_Vision
 */

if ( ! bv_opt( 'gallery_enable' ) ) {
	bv_section_placeholder( 'gallery' );
	return;
}

$bv_images = array();
for ( $bv_i = 1; $bv_i <= 6; $bv_i++ ) {
	if ( bv_opt( "gallery_{$bv_i}" ) ) {
		$bv_images[] = bv_opt( "gallery_{$bv_i}" );
	}
}
if ( ! $bv_images ) {
	bv_section_placeholder( 'gallery' );
	return;
}
?>
<section id="gallery" class="bv-section bv-gallery">
	<div class="bv-container">
		<?php bv_section_heading( bv_opt( 'gallery_eyebrow' ), bv_opt( 'gallery_title' ) ); ?>
		<div class="bv-gallery__grid">
			<?php foreach ( $bv_images as $bv_i => $bv_src ) : ?>
				<a class="bv-gallery__item bv-reveal" href="<?php echo esc_url( $bv_src ); ?>" data-lightbox="home">
					<img src="<?php echo esc_url( $bv_src ); ?>" alt="<?php echo esc_attr( sprintf( /* translators: %d: image number */ __( 'Gallery image %d', 'bhama-vision' ), $bv_i + 1 ) ); ?>" loading="lazy" decoding="async">
					<span class="bv-gallery__zoom"><?php bv_the_icon( 'zoom', 26 ); ?></span>
				</a>
			<?php endforeach; ?>
		</div>
	</div>
</section>
