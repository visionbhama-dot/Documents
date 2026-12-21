<?php
/**
 * Home: about section (also used on the About page template).
 *
 * @package Bhama_Vision
 */

if ( ! bv_opt( 'about_enable' ) ) {
	bv_section_placeholder( 'about' );
	return;
}

$bv_points = array_filter( array_map( 'trim', explode( "\n", (string) bv_opt( 'about_points' ) ) ) );
?>
<section id="about" class="bv-section bv-about">
	<div class="bv-container bv-about__grid">
		<div class="bv-about__media bv-reveal">
			<?php if ( bv_opt( 'about_image_1' ) ) : ?>
				<img class="bv-about__img1" src="<?php echo esc_url( bv_opt( 'about_image_1' ) ); ?>" alt="<?php echo esc_attr( bv_opt( 'about_title' ) ); ?>" loading="lazy" decoding="async">
			<?php endif; ?>
			<?php if ( bv_opt( 'about_image_2' ) ) : ?>
				<img class="bv-about__img2" src="<?php echo esc_url( bv_opt( 'about_image_2' ) ); ?>" alt="" loading="lazy" decoding="async">
			<?php endif; ?>
			<?php if ( bv_opt( 'about_badge_number' ) ) : ?>
				<div class="bv-about__badge">
					<strong><?php echo esc_html( bv_opt( 'about_badge_number' ) ); ?></strong>
					<span><?php echo esc_html( bv_opt( 'about_badge_label' ) ); ?></span>
				</div>
			<?php endif; ?>
		</div>
		<div class="bv-about__content bv-reveal">
			<?php if ( bv_opt( 'about_eyebrow' ) ) : ?>
				<span class="bv-eyebrow"><?php echo esc_html( bv_opt( 'about_eyebrow' ) ); ?></span>
			<?php endif; ?>
			<h2 class="bv-heading__title"><?php echo esc_html( bv_opt( 'about_title' ) ); ?></h2>
			<div class="bv-about__text"><?php echo wpautop( wp_kses_post( bv_opt( 'about_text' ) ) ); // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped ?></div>
			<?php if ( $bv_points ) : ?>
				<ul class="bv-checklist">
					<?php foreach ( $bv_points as $bv_point ) : ?>
						<li><?php bv_the_icon( 'check', 18 ); ?> <?php echo esc_html( $bv_point ); ?></li>
					<?php endforeach; ?>
				</ul>
			<?php endif; ?>
			<div class="bv-about__actions">
				<?php if ( bv_opt( 'about_btn_label' ) && ! is_page_template( 'page-templates/template-about.php' ) ) : ?>
					<a class="bv-btn bv-btn--primary" href="<?php echo esc_url( bv_url( bv_opt( 'about_btn_url' ) ) ); ?>"><?php echo esc_html( bv_opt( 'about_btn_label' ) ); ?> <?php bv_the_icon( 'arrow', 18 ); ?></a>
				<?php endif; ?>
				<?php if ( bv_opt( 'phone' ) ) : ?>
					<a class="bv-about__call" href="<?php echo esc_url( bv_tel( bv_opt( 'phone' ) ), array( 'tel' ) ); ?>">
						<span class="bv-about__call-icon"><?php bv_the_icon( 'phone', 20 ); ?></span>
						<span><small><?php esc_html_e( 'Call us', 'bhama-vision' ); ?></small><?php echo esc_html( bv_opt( 'phone' ) ); ?></span>
					</a>
				<?php endif; ?>
			</div>
		</div>
	</div>
</section>
