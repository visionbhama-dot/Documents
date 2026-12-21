<?php
/**
 * Home: highlights strip.
 *
 * @package Bhama_Vision
 */

if ( ! bv_opt( 'hl_enable' ) ) {
	bv_section_placeholder( 'highlights' );
	return;
}
?>
<section id="highlights" class="bv-highlights">
	<div class="bv-container bv-highlights__grid">
		<?php for ( $bv_i = 1; $bv_i <= 4; $bv_i++ ) : ?>
			<?php
			$bv_title = bv_opt( "hl_{$bv_i}_title" );
			if ( ! $bv_title ) {
				continue;
			}
			?>
			<div class="bv-highlight bv-reveal">
				<span class="bv-highlight__icon"><?php bv_the_icon( bv_opt( "hl_{$bv_i}_icon" ), 26 ); ?></span>
				<div>
					<h3 class="bv-highlight__title"><?php echo esc_html( $bv_title ); ?></h3>
					<p class="bv-highlight__text"><?php echo esc_html( bv_opt( "hl_{$bv_i}_text" ) ); ?></p>
				</div>
			</div>
		<?php endfor; ?>
	</div>
</section>
