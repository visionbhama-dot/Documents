<?php
/**
 * Home: why choose us.
 *
 * @package Bhama_Vision
 */

if ( ! bv_opt( 'why_enable' ) ) {
	bv_section_placeholder( 'why-us' );
	return;
}
?>
<section id="why-us" class="bv-section bv-why">
	<div class="bv-container">
		<?php bv_section_heading( bv_opt( 'why_eyebrow' ), bv_opt( 'why_title' ), bv_opt( 'why_text' ) ); ?>
		<div class="bv-why__grid">
			<?php for ( $bv_i = 1; $bv_i <= 6; $bv_i++ ) : ?>
				<?php
				$bv_title = bv_opt( "why_{$bv_i}_title" );
				if ( ! $bv_title ) {
					continue;
				}
				?>
				<div class="bv-feature bv-reveal">
					<span class="bv-feature__icon"><?php bv_the_icon( bv_opt( "why_{$bv_i}_icon" ), 28 ); ?></span>
					<h3 class="bv-feature__title"><?php echo esc_html( $bv_title ); ?></h3>
					<p class="bv-feature__text"><?php echo wp_kses_post( bv_opt( "why_{$bv_i}_text" ) ); ?></p>
				</div>
			<?php endfor; ?>
		</div>
	</div>
</section>
