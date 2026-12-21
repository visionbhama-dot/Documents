<?php
/**
 * Home: export process steps.
 *
 * @package Bhama_Vision
 */

if ( ! bv_opt( 'process_enable' ) ) {
	bv_section_placeholder( 'process' );
	return;
}
?>
<section id="process" class="bv-section bv-section--light bv-process">
	<div class="bv-container">
		<?php bv_section_heading( bv_opt( 'process_eyebrow' ), bv_opt( 'process_title' ) ); ?>
		<ol class="bv-process__steps">
			<?php
			$bv_n = 0;
			for ( $bv_i = 1; $bv_i <= 4; $bv_i++ ) :
				$bv_title = bv_opt( "process_{$bv_i}_title" );
				if ( ! $bv_title ) {
					continue;
				}
				++$bv_n;
				?>
				<li class="bv-step bv-reveal">
					<span class="bv-step__num"><?php echo esc_html( str_pad( (string) $bv_n, 2, '0', STR_PAD_LEFT ) ); ?></span>
					<h3 class="bv-step__title"><?php echo esc_html( $bv_title ); ?></h3>
					<p class="bv-step__text"><?php echo wp_kses_post( bv_opt( "process_{$bv_i}_text" ) ); ?></p>
				</li>
			<?php endfor; ?>
		</ol>
	</div>
</section>
