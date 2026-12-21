<?php
/**
 * Site footer.
 *
 * @package Bhama_Vision
 */

$bv_phone   = bv_opt( 'phone' );
$bv_phone_2 = bv_opt( 'phone_2' );
$bv_email   = bv_opt( 'email' );
?>
<footer class="bv-footer">
	<div class="bv-container bv-footer__grid">
		<div class="bv-footer__col bv-footer__about">
			<a class="bv-logo-text bv-logo-text--light" href="<?php echo esc_url( home_url( '/' ) ); ?>">
				<span class="bv-logo-text__main"><?php echo esc_html( bv_opt( 'logo_text' ) ? bv_opt( 'logo_text' ) : get_bloginfo( 'name' ) ); ?></span>
				<?php if ( bv_opt( 'logo_subtext' ) ) : ?>
					<span class="bv-logo-text__sub"><?php echo esc_html( bv_opt( 'logo_subtext' ) ); ?></span>
				<?php endif; ?>
			</a>
			<?php if ( bv_opt( 'footer_about' ) ) : ?>
				<p><?php echo wp_kses_post( bv_opt( 'footer_about' ) ); ?></p>
			<?php endif; ?>
			<?php $bv_social = bv_social_links(); ?>
			<?php if ( $bv_social ) : ?>
				<div class="bv-social">
					<?php foreach ( $bv_social as $bv_net => $bv_link ) : ?>
						<a href="<?php echo esc_url( $bv_link ); ?>" target="_blank" rel="noopener" aria-label="<?php echo esc_attr( ucfirst( $bv_net ) ); ?>"><?php bv_the_icon( $bv_net, 16 ); ?></a>
					<?php endforeach; ?>
				</div>
			<?php endif; ?>
		</div>

		<div class="bv-footer__col">
			<h4 class="bv-footer__title"><?php esc_html_e( 'Quick Links', 'bhama-vision' ); ?></h4>
			<?php
			wp_nav_menu(
				array(
					'theme_location' => 'footer',
					'menu_class'     => 'bv-footer__links',
					'container'      => false,
					'depth'          => 1,
					'fallback_cb'    => 'bv_menu_fallback',
				)
			);
			?>
		</div>

		<div class="bv-footer__col">
				<h4 class="bv-footer__title"><?php esc_html_e( 'Collections', 'bhama-vision' ); ?></h4>
				<ul class="bv-footer__links">
					<?php
					$bv_terms = get_terms(
						array(
							'taxonomy'   => 'bv_product_cat',
							'hide_empty' => false,
							'number'     => 6,
							'parent'     => 0,
						)
					);
					if ( ! is_wp_error( $bv_terms ) && $bv_terms ) :
						foreach ( $bv_terms as $bv_term ) :
							?>
							<li><a href="<?php echo esc_url( get_term_link( $bv_term ) ); ?>"><?php echo esc_html( $bv_term->name ); ?></a></li>
							<?php
						endforeach;
					else :
						?>
						<li><a href="<?php echo esc_url( get_post_type_archive_link( 'bv_product' ) ); ?>"><?php esc_html_e( 'All Products', 'bhama-vision' ); ?></a></li>
					<?php endif; ?>
				</ul>
		</div>

		<div class="bv-footer__col">
			<h4 class="bv-footer__title"><?php esc_html_e( 'Contact Us', 'bhama-vision' ); ?></h4>
			<ul class="bv-footer__contact">
				<?php if ( bv_opt( 'address' ) ) : ?>
					<li><?php bv_the_icon( 'map', 18 ); ?><span><?php echo nl2br( esc_html( bv_opt( 'address' ) ) ); ?></span></li>
				<?php endif; ?>
				<?php if ( $bv_phone ) : ?>
					<li><?php bv_the_icon( 'phone', 18 ); ?><span><a href="<?php echo esc_url( bv_tel( $bv_phone ), array( 'tel' ) ); ?>"><?php echo esc_html( $bv_phone ); ?></a><?php if ( $bv_phone_2 ) : ?><br><a href="<?php echo esc_url( bv_tel( $bv_phone_2 ), array( 'tel' ) ); ?>"><?php echo esc_html( $bv_phone_2 ); ?></a><?php endif; ?></span></li>
				<?php endif; ?>
				<?php if ( $bv_email ) : ?>
					<li><?php bv_the_icon( 'mail', 18 ); ?><span><a href="<?php echo esc_url( 'mailto:' . $bv_email ); ?>"><?php echo esc_html( $bv_email ); ?></a></span></li>
				<?php endif; ?>
				<?php if ( bv_opt( 'hours' ) ) : ?>
					<li><?php bv_the_icon( 'clock', 18 ); ?><span><?php echo esc_html( bv_opt( 'hours' ) ); ?></span></li>
				<?php endif; ?>
			</ul>
		</div>
	</div>

	<div class="bv-footer__bottom">
		<div class="bv-container bv-footer__bottom-inner">
			<p><?php echo wp_kses_post( bv_replace_year( bv_opt( 'footer_copyright' ) ) ); ?></p>
			<?php if ( bv_opt( 'footer_credit' ) ) : ?>
				<p><?php echo wp_kses_post( bv_opt( 'footer_credit' ) ); ?></p>
			<?php endif; ?>
		</div>
	</div>
</footer>

<?php if ( bv_opt( 'show_whatsapp_btn' ) && bv_whatsapp_url() ) : ?>
	<a class="bv-whatsapp" href="<?php echo esc_url( bv_whatsapp_url() ); ?>" target="_blank" rel="noopener" aria-label="<?php esc_attr_e( 'Chat on WhatsApp', 'bhama-vision' ); ?>"><?php bv_the_icon( 'whatsapp', 28 ); ?></a>
<?php endif; ?>
<button class="bv-totop" type="button" aria-label="<?php esc_attr_e( 'Back to top', 'bhama-vision' ); ?>"><?php bv_the_icon( 'arrow-up', 20 ); ?></button>

<div class="bv-modal" id="bv-quote-modal" role="dialog" aria-modal="true" aria-labelledby="bv-modal-title" hidden>
	<div class="bv-modal__backdrop" data-close></div>
	<div class="bv-modal__box">
		<button class="bv-modal__close" type="button" data-close aria-label="<?php esc_attr_e( 'Close', 'bhama-vision' ); ?>"><?php bv_the_icon( 'close', 22 ); ?></button>
		<span class="bv-eyebrow"><?php esc_html_e( 'Quick Enquiry', 'bhama-vision' ); ?></span>
		<h3 id="bv-modal-title" class="bv-modal__title"><?php esc_html_e( 'Request a Quote', 'bhama-vision' ); ?></h3>
		<?php
		bv_enquiry_form(
			array(
				'compact' => true,
				'product' => is_singular( 'bv_product' ) ? get_the_title( get_queried_object_id() ) : '',
			)
		);
		?>
	</div>
</div>

<?php wp_footer(); ?>
</body>
</html>
