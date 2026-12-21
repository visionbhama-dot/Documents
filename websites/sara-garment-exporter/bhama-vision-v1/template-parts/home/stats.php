<?php
/**
 * Home: statistics band.
 *
 * @package Bhama_Vision
 */

if ( ! bv_opt( 'stats_enable' ) ) {
	bv_section_placeholder( 'stats' );
	return;
}
$bv_img = bv_opt( 'stats_image' );
?>
<section id="stats" class="bv-stats"<?php echo $bv_img ? ' style="background-image:url(\'' . esc_url( $bv_img ) . '\')"' : ''; ?>>
	<div class="bv-container bv-stats__grid">
		<?php for ( $bv_i = 1; $bv_i <= 4; $bv_i++ ) : ?>
			<?php
			$bv_num = bv_opt( "stat_{$bv_i}_number" );
			if ( '' === (string) $bv_num ) {
				continue;
			}
			$bv_digits = preg_replace( '/[^0-9]/', '', (string) $bv_num );
			?>
			<div class="bv-stat bv-reveal">
				<span class="bv-stat__number"><span class="bv-counter" data-target="<?php echo esc_attr( $bv_digits ); ?>"><?php echo esc_html( $bv_num ); ?></span><span class="bv-stat__suffix"><?php echo esc_html( bv_opt( "stat_{$bv_i}_suffix" ) ); ?></span></span>
				<span class="bv-stat__label"><?php echo esc_html( bv_opt( "stat_{$bv_i}_label" ) ); ?></span>
			</div>
		<?php endfor; ?>
	</div>
</section>
