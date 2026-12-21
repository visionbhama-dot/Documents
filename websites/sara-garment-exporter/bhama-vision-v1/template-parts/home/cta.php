<?php
/**
 * Home: call-to-action band.
 *
 * @package Bhama_Vision
 */

if ( ! bv_opt( 'cta_enable' ) ) {
	bv_section_placeholder( 'cta' );
	return;
}
$bv_img = bv_opt( 'cta_image' );
?>
<section id="cta" class="bv-cta"<?php echo $bv_img ? ' style="background-image:url(\'' . esc_url( $bv_img ) . '\')"' : ''; ?>>
	<div class="bv-container bv-cta__inner bv-reveal">
		<div>
			<h2 class="bv-cta__title"><?php echo esc_html( bv_opt( 'cta_title' ) ); ?></h2>
			<?php if ( bv_opt( 'cta_text' ) ) : ?>
				<p class="bv-cta__text"><?php echo wp_kses_post( bv_opt( 'cta_text' ) ); ?></p>
			<?php endif; ?>
		</div>
		<div class="bv-cta__buttons">
			<?php if ( bv_opt( 'cta_btn_label' ) ) : ?>
				<a class="bv-btn bv-btn--accent" href="<?php echo esc_url( bv_url( bv_opt( 'cta_btn_url' ) ) ); ?>"><?php echo esc_html( bv_opt( 'cta_btn_label' ) ); ?> <?php bv_the_icon( 'arrow', 18 ); ?></a>
			<?php endif; ?>
			<?php if ( bv_whatsapp_url() ) : ?>
				<a class="bv-btn bv-btn--whatsapp" href="<?php echo esc_url( bv_whatsapp_url() ); ?>" target="_blank" rel="noopener"><?php bv_the_icon( 'whatsapp', 18 ); ?> <?php esc_html_e( 'WhatsApp', 'bhama-vision' ); ?></a>
			<?php endif; ?>
		</div>
	</div>
</section>
