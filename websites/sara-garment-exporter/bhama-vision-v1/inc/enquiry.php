<?php
/**
 * Enquiry / quote form. Every submission is saved under "Enquiries" in the
 * dashboard and emailed to the configured address.
 *
 * Shortcode: [bv_enquiry_form product="Optional product name" title="Optional heading"]
 *
 * @package Bhama_Vision
 */

defined( 'ABSPATH' ) || exit;

/**
 * Render the enquiry form.
 *
 * @param array $args { product, title, compact }.
 * @return string
 */
function bv_get_enquiry_form( $args = array() ) {
	static $instance = 0;
	++$instance;

	$args = wp_parse_args(
		$args,
		array(
			'product' => '',
			'title'   => '',
			'compact' => false,
		)
	);

	$status = isset( $_GET['enquiry'] ) ? sanitize_key( wp_unslash( $_GET['enquiry'] ) ) : ''; // phpcs:ignore WordPress.Security.NonceVerification.Recommended -- display only.
	$uid    = 'bv-form-' . $instance;

	ob_start();
	?>
	<form class="bv-form<?php echo $args['compact'] ? ' bv-form--compact' : ''; ?>" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>" method="post">
		<?php if ( $args['title'] ) : ?>
			<h3 class="bv-form__title"><?php echo esc_html( $args['title'] ); ?></h3>
		<?php endif; ?>

		<?php if ( 1 === $instance || $args['compact'] ) : ?>
			<?php if ( 'sent' === $status ) : ?>
				<div class="bv-notice bv-notice--success" role="status"><?php bv_the_icon( 'check', 18 ); ?> <?php esc_html_e( 'Thank you! Your enquiry has been received. We will get back to you shortly.', 'bhama-vision' ); ?></div>
			<?php elseif ( 'invalid' === $status ) : ?>
				<div class="bv-notice bv-notice--error" role="alert"><?php esc_html_e( 'Please enter your name, a valid email or phone number, and a message.', 'bhama-vision' ); ?></div>
			<?php elseif ( 'limit' === $status ) : ?>
				<div class="bv-notice bv-notice--error" role="alert"><?php esc_html_e( 'You have sent several enquiries recently. Please try again later or call us directly.', 'bhama-vision' ); ?></div>
			<?php elseif ( 'error' === $status ) : ?>
				<div class="bv-notice bv-notice--error" role="alert"><?php esc_html_e( 'Sorry, something went wrong. Please try again or contact us by phone or WhatsApp.', 'bhama-vision' ); ?></div>
			<?php endif; ?>
		<?php endif; ?>

		<input type="hidden" name="action" value="bv_enquiry">
		<?php wp_nonce_field( 'bv_enquiry', 'bv_nonce', false ); ?>
		<input type="hidden" name="bv_page" value="<?php echo esc_url( home_url( add_query_arg( array() ) ) ); ?>">
		<div class="bv-hp" aria-hidden="true"><label>Website<input type="text" name="bv_website" tabindex="-1" autocomplete="off"></label></div>

		<div class="bv-form__grid">
			<p class="bv-field">
				<label for="<?php echo esc_attr( $uid ); ?>-name"><?php esc_html_e( 'Your name', 'bhama-vision' ); ?> <span aria-hidden="true">*</span></label>
				<input id="<?php echo esc_attr( $uid ); ?>-name" type="text" name="bv_name" required maxlength="100" autocomplete="name">
			</p>
			<p class="bv-field">
				<label for="<?php echo esc_attr( $uid ); ?>-email"><?php esc_html_e( 'Email', 'bhama-vision' ); ?></label>
				<input id="<?php echo esc_attr( $uid ); ?>-email" type="email" name="bv_email" maxlength="120" autocomplete="email">
			</p>
			<p class="bv-field">
				<label for="<?php echo esc_attr( $uid ); ?>-phone"><?php esc_html_e( 'Phone / WhatsApp', 'bhama-vision' ); ?></label>
				<input id="<?php echo esc_attr( $uid ); ?>-phone" type="tel" name="bv_phone" maxlength="30" autocomplete="tel">
			</p>
			<p class="bv-field">
				<label for="<?php echo esc_attr( $uid ); ?>-country"><?php esc_html_e( 'Country', 'bhama-vision' ); ?></label>
				<input id="<?php echo esc_attr( $uid ); ?>-country" type="text" name="bv_country" maxlength="60" autocomplete="country-name">
			</p>
			<?php if ( ! $args['compact'] ) : ?>
			<p class="bv-field">
				<label for="<?php echo esc_attr( $uid ); ?>-company"><?php esc_html_e( 'Company', 'bhama-vision' ); ?></label>
				<input id="<?php echo esc_attr( $uid ); ?>-company" type="text" name="bv_company" maxlength="120" autocomplete="organization">
			</p>
			<p class="bv-field">
				<label for="<?php echo esc_attr( $uid ); ?>-qty"><?php esc_html_e( 'Approx. quantity', 'bhama-vision' ); ?></label>
				<input id="<?php echo esc_attr( $uid ); ?>-qty" type="text" name="bv_quantity" maxlength="60" placeholder="<?php esc_attr_e( 'e.g. 200 pieces', 'bhama-vision' ); ?>">
			</p>
			<?php endif; ?>
			<p class="bv-field bv-field--full">
				<label for="<?php echo esc_attr( $uid ); ?>-product"><?php esc_html_e( 'Product / subject', 'bhama-vision' ); ?></label>
				<input id="<?php echo esc_attr( $uid ); ?>-product" type="text" name="bv_product" maxlength="200" value="<?php echo esc_attr( $args['product'] ); ?>">
			</p>
			<p class="bv-field bv-field--full">
				<label for="<?php echo esc_attr( $uid ); ?>-message"><?php esc_html_e( 'Your requirement', 'bhama-vision' ); ?> <span aria-hidden="true">*</span></label>
				<textarea id="<?php echo esc_attr( $uid ); ?>-message" name="bv_message" rows="<?php echo $args['compact'] ? 3 : 5; ?>" required maxlength="3000"></textarea>
			</p>
		</div>
		<button type="submit" class="bv-btn bv-btn--primary bv-btn--block"><?php esc_html_e( 'Send Enquiry', 'bhama-vision' ); ?> <?php bv_the_icon( 'arrow', 18 ); ?></button>
		<p class="bv-form__note"><?php esc_html_e( 'We usually reply within one working day. Your details are only used to answer your enquiry.', 'bhama-vision' ); ?></p>
	</form>
	<?php
	return ob_get_clean();
}

/**
 * Echo the enquiry form.
 *
 * @param array $args Args.
 */
function bv_enquiry_form( $args = array() ) {
	echo bv_get_enquiry_form( $args ); // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped -- escaped inside.
}

/**
 * Shortcode.
 *
 * @param array $atts Attributes.
 * @return string
 */
function bv_enquiry_shortcode( $atts ) {
	$atts = shortcode_atts(
		array(
			'product' => '',
			'title'   => '',
		),
		$atts,
		'bv_enquiry_form'
	);
	return bv_get_enquiry_form( $atts );
}
add_shortcode( 'bv_enquiry_form', 'bv_enquiry_shortcode' );

/**
 * Handle submission.
 */
function bv_handle_enquiry() {
	$back = wp_get_referer() ? wp_get_referer() : home_url( '/' );
	$back = remove_query_arg( 'enquiry', $back );

	$redirect = function ( $status ) use ( $back ) {
		wp_safe_redirect( add_query_arg( 'enquiry', $status, $back ) . '#enquiry' );
		exit;
	};

	if ( ! isset( $_POST['bv_nonce'] ) || ! wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['bv_nonce'] ) ), 'bv_enquiry' ) ) {
		$redirect( 'error' );
	}

	// Honeypot: bots fill hidden fields. Pretend success.
	if ( ! empty( $_POST['bv_website'] ) ) {
		$redirect( 'sent' );
	}

	$field = function ( $key, $type = 'text' ) {
		if ( ! isset( $_POST[ $key ] ) ) { // phpcs:ignore WordPress.Security.NonceVerification.Missing -- verified above.
			return '';
		}
		$raw = wp_unslash( $_POST[ $key ] ); // phpcs:ignore WordPress.Security.NonceVerification.Missing,WordPress.Security.ValidatedSanitizedInput.InputNotSanitized
		if ( 'email' === $type ) {
			return sanitize_email( $raw );
		}
		if ( 'textarea' === $type ) {
			return sanitize_textarea_field( $raw );
		}
		if ( 'url' === $type ) {
			return esc_url_raw( $raw );
		}
		return sanitize_text_field( $raw );
	};

	$data = array(
		'name'     => mb_substr( $field( 'bv_name' ), 0, 100 ),
		'email'    => mb_substr( $field( 'bv_email', 'email' ), 0, 120 ),
		'phone'    => mb_substr( $field( 'bv_phone' ), 0, 30 ),
		'country'  => mb_substr( $field( 'bv_country' ), 0, 60 ),
		'company'  => mb_substr( $field( 'bv_company' ), 0, 120 ),
		'quantity' => mb_substr( $field( 'bv_quantity' ), 0, 60 ),
		'product'  => mb_substr( $field( 'bv_product' ), 0, 200 ),
		'message'  => mb_substr( $field( 'bv_message', 'textarea' ), 0, 3000 ),
		'page'     => $field( 'bv_page', 'url' ),
	);

	if ( '' === $data['name'] || '' === $data['message'] || ( ! is_email( $data['email'] ) && strlen( preg_replace( '/\D/', '', $data['phone'] ) ) < 7 ) ) {
		$redirect( 'invalid' );
	}

	// Basic rate limit: 5 enquiries per hour per IP.
	$ip   = isset( $_SERVER['REMOTE_ADDR'] ) ? sanitize_text_field( wp_unslash( $_SERVER['REMOTE_ADDR'] ) ) : '';
	$key  = 'bv_enq_' . md5( $ip . wp_salt( 'nonce' ) );
	$hits = (int) get_transient( $key );
	if ( $hits >= 5 ) {
		$redirect( 'limit' );
	}
	set_transient( $key, $hits + 1, HOUR_IN_SECONDS );

	$post_id = wp_insert_post(
		array(
			'post_type'   => 'bv_enquiry',
			'post_status' => 'private',
			'post_title'  => $data['name'],
		),
		true
	);
	if ( is_wp_error( $post_id ) ) {
		$redirect( 'error' );
	}
	foreach ( $data as $k => $v ) {
		if ( 'name' !== $k ) {
			update_post_meta( $post_id, '_bv_' . $k, $v );
		}
	}
	update_option( 'bv_unread_enquiries', (int) get_option( 'bv_unread_enquiries', 0 ) + 1, false );

	// Email notification.
	$to = bv_opt( 'enquiry_email' );
	if ( ! is_email( $to ) ) {
		$to = bv_opt( 'email' );
	}
	if ( ! is_email( $to ) ) {
		$to = get_option( 'admin_email' );
	}
	/* translators: 1: site name, 2: sender name. */
	$subject = sprintf( __( '[%1$s] New enquiry from %2$s', 'bhama-vision' ), wp_specialchars_decode( get_bloginfo( 'name' ), ENT_QUOTES ), $data['name'] );
	$lines   = array(
		__( 'Name', 'bhama-vision' )     => $data['name'],
		__( 'Email', 'bhama-vision' )    => $data['email'],
		__( 'Phone', 'bhama-vision' )    => $data['phone'],
		__( 'Country', 'bhama-vision' )  => $data['country'],
		__( 'Company', 'bhama-vision' )  => $data['company'],
		__( 'Quantity', 'bhama-vision' ) => $data['quantity'],
		__( 'Product', 'bhama-vision' )  => $data['product'],
		__( 'Page', 'bhama-vision' )     => $data['page'],
	);
	$body = '';
	foreach ( $lines as $label => $value ) {
		if ( '' !== $value ) {
			$body .= $label . ': ' . $value . "\n";
		}
	}
	$body   .= "\n" . __( 'Message', 'bhama-vision' ) . ":\n" . $data['message'] . "\n\n";
	$body   .= __( 'View all enquiries:', 'bhama-vision' ) . ' ' . admin_url( 'edit.php?post_type=bv_enquiry' ) . "\n";
	$headers = array();
	if ( is_email( $data['email'] ) ) {
		$headers[] = 'Reply-To: ' . str_replace( array( "\r", "\n", '<', '>' ), '', $data['name'] ) . ' <' . $data['email'] . '>';
	}
	wp_mail( $to, $subject, $body, $headers );

	$redirect( 'sent' );
}
add_action( 'admin_post_bv_enquiry', 'bv_handle_enquiry' );
add_action( 'admin_post_nopriv_bv_enquiry', 'bv_handle_enquiry' );
