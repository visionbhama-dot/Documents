<?php
/**
 * Appearance > Bhama Vision Setup: demo import and quick links.
 *
 * @package Bhama_Vision
 */

defined( 'ABSPATH' ) || exit;

/**
 * Register the setup page.
 */
function bv_admin_menu() {
	add_theme_page(
		__( 'Bhama Vision Setup', 'bhama-vision' ),
		__( 'Bhama Vision Setup', 'bhama-vision' ),
		'edit_theme_options',
		'bv-setup',
		'bv_setup_page'
	);
}
add_action( 'admin_menu', 'bv_admin_menu' );

/**
 * Handle the import button.
 */
function bv_handle_demo_import() {
	if ( ! current_user_can( 'edit_theme_options' ) || ! current_user_can( 'upload_files' ) ) {
		wp_die( esc_html__( 'You do not have permission to do this.', 'bhama-vision' ) );
	}
	check_admin_referer( 'bv_demo_import' );
	$summary = bv_run_demo_import();
	set_transient( 'bv_import_summary', $summary, 60 );
	wp_safe_redirect( admin_url( 'themes.php?page=bv-setup&imported=1' ) );
	exit;
}
add_action( 'admin_post_bv_demo_import', 'bv_handle_demo_import' );

/**
 * Dismiss the setup notice.
 */
function bv_handle_dismiss_notice() {
	if ( ! current_user_can( 'edit_theme_options' ) ) {
		wp_die( esc_html__( 'You do not have permission to do this.', 'bhama-vision' ) );
	}
	check_admin_referer( 'bv_dismiss_notice' );
	update_option( 'bv_notice_dismissed', 1, false );
	wp_safe_redirect( wp_get_referer() ? wp_get_referer() : admin_url() );
	exit;
}
add_action( 'admin_post_bv_dismiss_notice', 'bv_handle_dismiss_notice' );

/**
 * Admin notice prompting demo import after activation.
 */
function bv_setup_notice() {
	if ( get_option( 'bv_demo_imported' ) || get_option( 'bv_notice_dismissed' ) || ! current_user_can( 'edit_theme_options' ) ) {
		return;
	}
	$screen = get_current_screen();
	if ( $screen && 'appearance_page_bv-setup' === $screen->id ) {
		return;
	}
	?>
	<div class="notice notice-info">
		<p><strong><?php esc_html_e( 'Welcome to Bhama Vision V1!', 'bhama-vision' ); ?></strong> <?php esc_html_e( 'Import the demo products, collections, pages and menus to get a complete website in one click. You can edit or delete everything afterwards.', 'bhama-vision' ); ?></p>
		<p>
			<a class="button button-primary" href="<?php echo esc_url( admin_url( 'themes.php?page=bv-setup' ) ); ?>"><?php esc_html_e( 'Open Setup', 'bhama-vision' ); ?></a>
			<a class="button-link" style="margin-left:10px" href="<?php echo esc_url( wp_nonce_url( admin_url( 'admin-post.php?action=bv_dismiss_notice' ), 'bv_dismiss_notice' ) ); ?>"><?php esc_html_e( 'Dismiss', 'bhama-vision' ); ?></a>
		</p>
	</div>
	<?php
}
add_action( 'admin_notices', 'bv_setup_notice' );

/**
 * Render the setup page.
 */
function bv_setup_page() {
	$imported = get_option( 'bv_demo_imported' );
	$summary  = get_transient( 'bv_import_summary' );
	$cards    = array(
		array( __( 'Edit homepage sections', 'bhama-vision' ), __( 'Hero slider, about, stats, process, gallery, call to action and more.', 'bhama-vision' ), admin_url( 'customize.php?autofocus[panel]=bv_panel&url=' . rawurlencode( home_url( '/' ) ) ) ),
		array( __( 'Add a product', 'bhama-vision' ), __( 'Title, description, images, gallery, fabric, sizes, MOQ and more.', 'bhama-vision' ), admin_url( 'post-new.php?post_type=bv_product' ) ),
		array( __( 'Manage collections', 'bhama-vision' ), __( 'Create product categories and set an image for each.', 'bhama-vision' ), admin_url( 'edit-tags.php?taxonomy=bv_product_cat&post_type=bv_product' ) ),
		array( __( 'View enquiries', 'bhama-vision' ), __( 'Every form submission is saved here, even if email delivery fails.', 'bhama-vision' ), admin_url( 'edit.php?post_type=bv_enquiry' ) ),
		array( __( 'Business & contact details', 'bhama-vision' ), __( 'Address, phone, WhatsApp, email, opening hours, map and social links.', 'bhama-vision' ), admin_url( 'customize.php?autofocus[section]=bv_contact' ) ),
		array( __( 'Logo & site title', 'bhama-vision' ), __( 'Upload your logo and site icon (favicon).', 'bhama-vision' ), admin_url( 'customize.php?autofocus[section]=title_tagline' ) ),
		array( __( 'Colours & header', 'bhama-vision' ), __( 'Brand colours, top bar, header button and WhatsApp button.', 'bhama-vision' ), admin_url( 'customize.php?autofocus[section]=bv_brand' ) ),
		array( __( 'Menus', 'bhama-vision' ), __( 'Edit the main menu and footer quick links.', 'bhama-vision' ), admin_url( 'nav-menus.php' ) ),
		array( __( 'Testimonials', 'bhama-vision' ), __( 'Add client reviews shown on the homepage and About page.', 'bhama-vision' ), admin_url( 'edit.php?post_type=bv_testimonial' ) ),
	);
	?>
	<div class="wrap bv-setup">
		<div class="bv-setup__hero">
			<h1><?php esc_html_e( 'Bhama Vision V1', 'bhama-vision' ); ?></h1>
			<p><?php esc_html_e( 'Your website is fully editable from the WordPress dashboard. Start by importing the demo content, then replace the text and images with your own.', 'bhama-vision' ); ?></p>
			<?php if ( $imported ) : ?>
				<p><strong>&#10003; <?php esc_html_e( 'Demo content has been imported.', 'bhama-vision' ); ?></strong>
				<?php if ( $summary ) : ?>
					<?php
					/* translators: 1: products, 2: collections, 3: pages, 4: posts, 5: testimonials. */
					echo esc_html( sprintf( __( 'Added %1$d products, %2$d collections, %3$d pages, %4$d blog posts and %5$d testimonials.', 'bhama-vision' ), $summary['products'], $summary['collections'], $summary['pages'], $summary['posts'], $summary['testimonials'] ) );
					?>
				<?php endif; ?>
				</p>
				<a class="button button-hero" href="<?php echo esc_url( home_url( '/' ) ); ?>" target="_blank" rel="noopener"><?php esc_html_e( 'View website', 'bhama-vision' ); ?></a>
			<?php endif; ?>
			<form method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>" style="display:inline-block;margin-left:<?php echo $imported ? '8px' : '0'; ?>">
				<input type="hidden" name="action" value="bv_demo_import">
				<?php wp_nonce_field( 'bv_demo_import' ); ?>
				<button type="submit" class="button <?php echo $imported ? '' : 'button-hero'; ?>" onclick="this.disabled=true;this.innerText='<?php echo esc_js( __( 'Importing… please wait', 'bhama-vision' ) ); ?>';this.form.submit();">
					<?php echo $imported ? esc_html__( 'Re-run import (adds anything missing)', 'bhama-vision' ) : esc_html__( 'Import demo content', 'bhama-vision' ); ?>
				</button>
			</form>
		</div>

		<div class="bv-setup__grid">
			<?php foreach ( $cards as $card ) : ?>
				<div class="bv-setup__card">
					<h3><?php echo esc_html( $card[0] ); ?></h3>
					<p><?php echo esc_html( $card[1] ); ?></p>
					<a class="button" href="<?php echo esc_url( $card[2] ); ?>"><?php esc_html_e( 'Open', 'bhama-vision' ); ?></a>
				</div>
			<?php endforeach; ?>
		</div>

		<h2 style="margin-top:32px"><?php esc_html_e( 'Shortcode', 'bhama-vision' ); ?></h2>
		<p><?php esc_html_e( 'Place an enquiry form on any page or post with:', 'bhama-vision' ); ?> <code>[bv_enquiry_form]</code> <?php esc_html_e( 'or', 'bhama-vision' ); ?> <code>[bv_enquiry_form title="Request a quote" product="Silk Sarees"]</code></p>
	</div>
	<?php
}
