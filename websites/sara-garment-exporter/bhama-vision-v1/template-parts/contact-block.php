<?php
/**
 * Contact details + enquiry form + map.
 *
 * @package Bhama_Vision
 */

$bv_phone = bv_opt( 'phone' );
$bv_email = bv_opt( 'email' );
$bv_map   = bv_opt( 'map_query' );
?>
<section id="contact" class="bv-section bv-contact">
	<div class="bv-container">
		<?php bv_section_heading( bv_opt( 'contact_eyebrow' ), bv_opt( 'contact_title' ), bv_opt( 'contact_text' ) ); ?>
		<div class="bv-contact__grid">
			<div class="bv-contact__info bv-reveal">
				<?php if ( bv_opt( 'address' ) ) : ?>
					<div class="bv-info-card">
						<span class="bv-info-card__icon"><?php bv_the_icon( 'map', 22 ); ?></span>
						<div>
							<h3><?php esc_html_e( 'Visit Our Showroom', 'bhama-vision' ); ?></h3>
							<p><?php echo nl2br( esc_html( bv_opt( 'address' ) ) ); ?></p>
							<?php if ( $bv_map ) : ?>
								<a class="bv-link" href="<?php echo esc_url( 'https://www.google.com/maps/search/?api=1&query=' . rawurlencode( $bv_map ) ); ?>" target="_blank" rel="noopener"><?php esc_html_e( 'Get directions', 'bhama-vision' ); ?> <?php bv_the_icon( 'arrow', 14 ); ?></a>
							<?php endif; ?>
						</div>
					</div>
				<?php endif; ?>
				<?php if ( $bv_phone ) : ?>
					<div class="bv-info-card">
						<span class="bv-info-card__icon"><?php bv_the_icon( 'phone', 22 ); ?></span>
						<div>
							<h3><?php esc_html_e( 'Call Us', 'bhama-vision' ); ?></h3>
							<p><a href="<?php echo esc_url( bv_tel( $bv_phone ), array( 'tel' ) ); ?>"><?php echo esc_html( $bv_phone ); ?></a>
							<?php if ( bv_opt( 'phone_2' ) ) : ?>
								<br><a href="<?php echo esc_url( bv_tel( bv_opt( 'phone_2' ) ), array( 'tel' ) ); ?>"><?php echo esc_html( bv_opt( 'phone_2' ) ); ?></a>
							<?php endif; ?>
							</p>
						</div>
					</div>
				<?php endif; ?>
				<?php if ( bv_whatsapp_url() ) : ?>
					<div class="bv-info-card">
						<span class="bv-info-card__icon bv-info-card__icon--wa"><?php bv_the_icon( 'whatsapp', 22 ); ?></span>
						<div>
							<h3><?php esc_html_e( 'WhatsApp', 'bhama-vision' ); ?></h3>
							<p><a href="<?php echo esc_url( bv_whatsapp_url() ); ?>" target="_blank" rel="noopener"><?php esc_html_e( 'Chat with us for catalogues & prices', 'bhama-vision' ); ?></a></p>
						</div>
					</div>
				<?php endif; ?>
				<?php if ( $bv_email ) : ?>
					<div class="bv-info-card">
						<span class="bv-info-card__icon"><?php bv_the_icon( 'mail', 22 ); ?></span>
						<div>
							<h3><?php esc_html_e( 'Email', 'bhama-vision' ); ?></h3>
							<p><a href="<?php echo esc_url( 'mailto:' . $bv_email ); ?>"><?php echo esc_html( $bv_email ); ?></a></p>
						</div>
					</div>
				<?php endif; ?>
				<?php if ( bv_opt( 'hours' ) ) : ?>
					<div class="bv-info-card">
						<span class="bv-info-card__icon"><?php bv_the_icon( 'clock', 22 ); ?></span>
						<div>
							<h3><?php esc_html_e( 'Opening Hours', 'bhama-vision' ); ?></h3>
							<p><?php echo esc_html( bv_opt( 'hours' ) ); ?></p>
						</div>
					</div>
				<?php endif; ?>
			</div>
			<div class="bv-contact__form bv-reveal" id="enquiry">
				<?php bv_enquiry_form( array( 'title' => __( 'Send Us an Enquiry', 'bhama-vision' ) ) ); ?>
			</div>
		</div>
	</div>
	<?php if ( bv_opt( 'show_map' ) && $bv_map ) : ?>
		<div class="bv-map">
			<iframe title="<?php esc_attr_e( 'Location map', 'bhama-vision' ); ?>" src="<?php echo esc_url( 'https://www.google.com/maps?q=' . rawurlencode( $bv_map ) . '&output=embed' ); ?>" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
		</div>
	<?php endif; ?>
</section>
