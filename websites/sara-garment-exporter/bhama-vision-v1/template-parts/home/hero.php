<?php
/**
 * Home: hero slider.
 *
 * @package Bhama_Vision
 */

if ( ! bv_opt( 'hero_enable' ) ) {
	bv_section_placeholder( 'hero' );
	return;
}

$bv_slides = array();
for ( $i = 1; $i <= 3; $i++ ) {
	$image = bv_opt( "hero_{$i}_image" );
	$title = bv_opt( "hero_{$i}_title" );
	if ( ! $image && ! $title ) {
		continue;
	}
	$bv_slides[] = array(
		'image'   => $image,
		'eyebrow' => bv_opt( "hero_{$i}_eyebrow" ),
		'title'   => $title,
		'text'    => bv_opt( "hero_{$i}_text" ),
		'b1l'     => bv_opt( "hero_{$i}_btn1_label" ),
		'b1u'     => bv_opt( "hero_{$i}_btn1_url" ),
		'b2l'     => bv_opt( "hero_{$i}_btn2_label" ),
		'b2u'     => bv_opt( "hero_{$i}_btn2_url" ),
	);
}
if ( ! $bv_slides ) {
	bv_section_placeholder( 'hero' );
	return;
}
?>
<section id="hero" class="bv-hero" data-autoplay="<?php echo bv_opt( 'hero_autoplay' ) ? '1' : '0'; ?>" aria-roledescription="carousel" aria-label="<?php esc_attr_e( 'Featured', 'bhama-vision' ); ?>">
	<?php foreach ( $bv_slides as $bv_i => $bv_slide ) : ?>
		<div class="bv-hero__slide<?php echo 0 === $bv_i ? ' is-active' : ''; ?>" role="group" aria-roledescription="slide" aria-label="<?php echo esc_attr( ( $bv_i + 1 ) . ' / ' . count( $bv_slides ) ); ?>"<?php echo 0 === $bv_i ? '' : ' aria-hidden="true"'; ?>>
			<?php if ( $bv_slide['image'] ) : ?>
				<img class="bv-hero__bg" src="<?php echo esc_url( $bv_slide['image'] ); ?>" alt="" <?php echo 0 === $bv_i ? 'fetchpriority="high"' : 'loading="lazy"'; ?> decoding="async">
			<?php endif; ?>
			<div class="bv-container bv-hero__content">
				<?php if ( $bv_slide['eyebrow'] ) : ?>
					<span class="bv-eyebrow bv-eyebrow--light"><?php echo esc_html( $bv_slide['eyebrow'] ); ?></span>
				<?php endif; ?>
				<?php if ( $bv_slide['title'] ) : ?>
					<?php if ( 0 === $bv_i ) : ?>
						<h1 class="bv-hero__title"><?php echo esc_html( $bv_slide['title'] ); ?></h1>
					<?php else : ?>
						<h2 class="bv-hero__title"><?php echo esc_html( $bv_slide['title'] ); ?></h2>
					<?php endif; ?>
				<?php endif; ?>
				<?php if ( $bv_slide['text'] ) : ?>
					<p class="bv-hero__text"><?php echo wp_kses_post( $bv_slide['text'] ); ?></p>
				<?php endif; ?>
				<div class="bv-hero__buttons">
					<?php if ( $bv_slide['b1l'] ) : ?>
						<a class="bv-btn bv-btn--accent" href="<?php echo esc_url( bv_url( $bv_slide['b1u'] ) ); ?>"><?php echo esc_html( $bv_slide['b1l'] ); ?> <?php bv_the_icon( 'arrow', 18 ); ?></a>
					<?php endif; ?>
					<?php if ( $bv_slide['b2l'] ) : ?>
						<a class="bv-btn bv-btn--ghost" href="<?php echo esc_url( bv_url( $bv_slide['b2u'] ) ); ?>"><?php echo esc_html( $bv_slide['b2l'] ); ?></a>
					<?php endif; ?>
				</div>
			</div>
		</div>
	<?php endforeach; ?>

	<?php if ( count( $bv_slides ) > 1 ) : ?>
		<div class="bv-hero__controls">
			<button class="bv-hero__arrow bv-hero__prev" type="button" aria-label="<?php esc_attr_e( 'Previous slide', 'bhama-vision' ); ?>"><?php bv_the_icon( 'chevron-l', 22 ); ?></button>
			<div class="bv-hero__dots">
				<?php foreach ( $bv_slides as $bv_i => $bv_slide ) : ?>
					<button type="button" class="bv-hero__dot<?php echo 0 === $bv_i ? ' is-active' : ''; ?>" aria-label="<?php echo esc_attr( sprintf( /* translators: %d: slide number */ __( 'Go to slide %d', 'bhama-vision' ), $bv_i + 1 ) ); ?>"></button>
				<?php endforeach; ?>
			</div>
			<button class="bv-hero__arrow bv-hero__next" type="button" aria-label="<?php esc_attr_e( 'Next slide', 'bhama-vision' ); ?>"><?php bv_the_icon( 'chevron-r', 22 ); ?></button>
		</div>
	<?php endif; ?>
	<a class="bv-hero__scroll" href="#highlights" aria-label="<?php esc_attr_e( 'Scroll down', 'bhama-vision' ); ?>"><span></span></a>
</section>
