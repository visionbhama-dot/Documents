<?php
/**
 * Meta boxes: product details & gallery, testimonial details, enquiry viewer,
 * collection images.
 *
 * @package Bhama_Vision
 */

defined( 'ABSPATH' ) || exit;

/**
 * Product detail fields.
 *
 * @return array key => [label, placeholder]
 */
function bv_product_fields() {
	return array(
		'code'      => array( __( 'Style code / SKU', 'bhama-vision' ), 'SGE-SR-101' ),
		'fabric'    => array( __( 'Fabric', 'bhama-vision' ), __( 'Pure silk with zari border', 'bhama-vision' ) ),
		'sizes'     => array( __( 'Sizes', 'bhama-vision' ), 'S, M, L, XL, XXL / Free size' ),
		'colors'    => array( __( 'Colours', 'bhama-vision' ), __( 'Magenta, Royal Blue, Gold', 'bhama-vision' ) ),
		'moq'       => array( __( 'Minimum order (MOQ)', 'bhama-vision' ), __( '50 pieces per colour', 'bhama-vision' ) ),
		'price'     => array( __( 'Price', 'bhama-vision' ), __( 'On request', 'bhama-vision' ) ),
		'lead_time' => array( __( 'Lead time', 'bhama-vision' ), __( '15–25 days', 'bhama-vision' ) ),
		'origin'    => array( __( 'Origin', 'bhama-vision' ), __( 'Made in India', 'bhama-vision' ) ),
	);
}

/**
 * Register meta for the REST API / block editor.
 */
function bv_register_meta() {
	foreach ( array_keys( bv_product_fields() ) as $key ) {
		register_post_meta(
			'bv_product',
			'_bv_' . $key,
			array(
				'type'              => 'string',
				'single'            => true,
				'show_in_rest'      => true,
				'sanitize_callback' => 'sanitize_text_field',
				'auth_callback'     => function () {
					return current_user_can( 'edit_posts' );
				},
			)
		);
	}
}
add_action( 'init', 'bv_register_meta' );

/**
 * Add meta boxes.
 */
function bv_add_meta_boxes() {
	add_meta_box( 'bv_product_details', __( 'Product Details', 'bhama-vision' ), 'bv_product_details_box', 'bv_product', 'normal', 'high' );
	add_meta_box( 'bv_product_gallery', __( 'Product Gallery', 'bhama-vision' ), 'bv_product_gallery_box', 'bv_product', 'side', 'default' );
	add_meta_box( 'bv_testimonial_details', __( 'Client Details', 'bhama-vision' ), 'bv_testimonial_box', 'bv_testimonial', 'normal', 'high' );
	add_meta_box( 'bv_enquiry_details', __( 'Enquiry Details', 'bhama-vision' ), 'bv_enquiry_box', 'bv_enquiry', 'normal', 'high' );
}
add_action( 'add_meta_boxes', 'bv_add_meta_boxes' );

/**
 * Product details meta box.
 *
 * @param WP_Post $post Post.
 */
function bv_product_details_box( $post ) {
	wp_nonce_field( 'bv_save_meta', 'bv_meta_nonce' );
	echo '<p class="description">' . esc_html__( 'These details appear in the specification table on the product page. Leave any field empty to hide it.', 'bhama-vision' ) . '</p>';
	echo '<table class="form-table bv-meta-table"><tbody>';
	foreach ( bv_product_fields() as $key => $field ) {
		$value = get_post_meta( $post->ID, '_bv_' . $key, true );
		if ( '' === $value && 'origin' === $key && 'auto-draft' === $post->post_status ) {
			$value = __( 'Made in India', 'bhama-vision' );
		}
		printf(
			'<tr><th><label for="bv_%1$s">%2$s</label></th><td><input type="text" class="widefat" id="bv_%1$s" name="bv_meta[%1$s]" value="%3$s" placeholder="%4$s"></td></tr>',
			esc_attr( $key ),
			esc_html( $field[0] ),
			esc_attr( $value ),
			esc_attr( $field[1] )
		);
	}
	$featured = get_post_meta( $post->ID, '_bv_featured', true );
	printf(
		'<tr><th>%1$s</th><td><label><input type="checkbox" name="bv_meta[featured]" value="1" %2$s> %3$s</label></td></tr>',
		esc_html__( 'Featured', 'bhama-vision' ),
		checked( $featured, '1', false ),
		esc_html__( 'Show this product in the "Featured Products" section on the homepage', 'bhama-vision' )
	);
	echo '</tbody></table>';
	echo '<p class="description">' . esc_html__( 'Tip: write a short summary in the "Excerpt" box. It appears next to the images on the product page and on product cards.', 'bhama-vision' ) . '</p>';
}

/**
 * Product gallery meta box.
 *
 * @param WP_Post $post Post.
 */
function bv_product_gallery_box( $post ) {
	$ids = array_filter( array_map( 'absint', explode( ',', (string) get_post_meta( $post->ID, '_bv_gallery', true ) ) ) );
	echo '<div class="bv-gallery-field">';
	echo '<ul class="bv-gallery-list">';
	foreach ( $ids as $id ) {
		$thumb = wp_get_attachment_image_url( $id, 'thumbnail' );
		if ( $thumb ) {
			printf( '<li data-id="%1$d"><img src="%2$s" alt=""><button type="button" class="bv-gallery-remove" aria-label="%3$s">&times;</button></li>', (int) $id, esc_url( $thumb ), esc_attr__( 'Remove image', 'bhama-vision' ) );
		}
	}
	echo '</ul>';
	printf( '<input type="hidden" name="bv_meta[gallery]" class="bv-gallery-input" value="%s">', esc_attr( implode( ',', $ids ) ) );
	printf( '<p><button type="button" class="button bv-gallery-add">%s</button></p>', esc_html__( 'Add / edit gallery images', 'bhama-vision' ) );
	echo '<p class="description">' . esc_html__( 'Extra images shown below the main product image. Drag to reorder.', 'bhama-vision' ) . '</p>';
	echo '</div>';
}

/**
 * Testimonial meta box.
 *
 * @param WP_Post $post Post.
 */
function bv_testimonial_box( $post ) {
	wp_nonce_field( 'bv_save_meta', 'bv_meta_nonce' );
	$role     = get_post_meta( $post->ID, '_bv_role', true );
	$location = get_post_meta( $post->ID, '_bv_location', true );
	$rating   = get_post_meta( $post->ID, '_bv_rating', true );
	$rating   = '' === $rating ? 5 : (int) $rating;
	echo '<p class="description">' . esc_html__( 'Title = client name. Main content = the testimonial text. Featured image = client photo or logo (optional).', 'bhama-vision' ) . '</p>';
	echo '<table class="form-table"><tbody>';
	printf( '<tr><th><label for="bv_role">%1$s</label></th><td><input class="widefat" id="bv_role" name="bv_meta[role]" value="%2$s" placeholder="%3$s"></td></tr>', esc_html__( 'Company / role', 'bhama-vision' ), esc_attr( $role ), esc_attr__( 'Boutique Owner', 'bhama-vision' ) );
	printf( '<tr><th><label for="bv_location">%1$s</label></th><td><input class="widefat" id="bv_location" name="bv_meta[location]" value="%2$s" placeholder="%3$s"></td></tr>', esc_html__( 'Location', 'bhama-vision' ), esc_attr( $location ), esc_attr__( 'London, UK', 'bhama-vision' ) );
	echo '<tr><th><label for="bv_rating">' . esc_html__( 'Rating', 'bhama-vision' ) . '</label></th><td><select id="bv_rating" name="bv_meta[rating]">';
	for ( $i = 5; $i >= 1; $i-- ) {
		printf( '<option value="%1$d" %2$s>%3$s</option>', (int) $i, selected( $rating, $i, false ), esc_html( str_repeat( '★', $i ) ) );
	}
	echo '</select></td></tr></tbody></table>';
}

/**
 * Enquiry viewer (read-only).
 *
 * @param WP_Post $post Post.
 */
function bv_enquiry_box( $post ) {
	$fields = array(
		'email'   => __( 'Email', 'bhama-vision' ),
		'phone'   => __( 'Phone', 'bhama-vision' ),
		'company' => __( 'Company', 'bhama-vision' ),
		'country' => __( 'Country', 'bhama-vision' ),
		'product' => __( 'Product / Subject', 'bhama-vision' ),
		'quantity' => __( 'Quantity', 'bhama-vision' ),
		'page'    => __( 'Sent from page', 'bhama-vision' ),
	);
	echo '<table class="widefat striped"><tbody>';
	echo '<tr><th style="width:180px">' . esc_html__( 'Name', 'bhama-vision' ) . '</th><td>' . esc_html( $post->post_title ) . '</td></tr>';
	foreach ( $fields as $key => $label ) {
		$value = (string) get_post_meta( $post->ID, '_bv_' . $key, true );
		if ( '' === $value ) {
			continue;
		}
		if ( 'email' === $key ) {
			$value_html = '<a href="' . esc_url( 'mailto:' . $value ) . '">' . esc_html( $value ) . '</a>';
		} elseif ( 'phone' === $key ) {
			$value_html = '<a href="' . esc_url( bv_tel( $value ) ) . '">' . esc_html( $value ) . '</a>';
		} elseif ( 'page' === $key ) {
			$value_html = '<a href="' . esc_url( $value ) . '" target="_blank" rel="noopener">' . esc_html( $value ) . '</a>';
		} else {
			$value_html = esc_html( $value );
		}
		echo '<tr><th>' . esc_html( $label ) . '</th><td>' . $value_html . '</td></tr>'; // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped
	}
	echo '<tr><th>' . esc_html__( 'Message', 'bhama-vision' ) . '</th><td>' . nl2br( esc_html( get_post_meta( $post->ID, '_bv_message', true ) ) ) . '</td></tr>';
	echo '<tr><th>' . esc_html__( 'Received', 'bhama-vision' ) . '</th><td>' . esc_html( get_the_date( 'j M Y, g:i a', $post ) ) . '</td></tr>';
	echo '</tbody></table>';
	$email = get_post_meta( $post->ID, '_bv_email', true );
	if ( $email ) {
		echo '<p><a class="button button-primary" href="' . esc_url( 'mailto:' . $email . '?subject=' . rawurlencode( 'Re: ' . get_post_meta( $post->ID, '_bv_product', true ) ) ) . '">' . esc_html__( 'Reply by email', 'bhama-vision' ) . '</a></p>';
	}
}

/**
 * Save product and testimonial meta.
 *
 * @param int $post_id Post ID.
 */
function bv_save_meta( $post_id ) {
	if ( ! isset( $_POST['bv_meta_nonce'] ) || ! wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['bv_meta_nonce'] ) ), 'bv_save_meta' ) ) {
		return;
	}
	if ( defined( 'DOING_AUTOSAVE' ) && DOING_AUTOSAVE ) {
		return;
	}
	if ( ! current_user_can( 'edit_post', $post_id ) ) {
		return;
	}
	$data = isset( $_POST['bv_meta'] ) && is_array( $_POST['bv_meta'] ) ? wp_unslash( $_POST['bv_meta'] ) : array(); // phpcs:ignore WordPress.Security.ValidatedSanitizedInput.InputNotSanitized -- sanitised per field below.
	$type = get_post_type( $post_id );

	if ( 'bv_product' === $type ) {
		foreach ( array_keys( bv_product_fields() ) as $key ) {
			update_post_meta( $post_id, '_bv_' . $key, isset( $data[ $key ] ) ? sanitize_text_field( $data[ $key ] ) : '' );
		}
		update_post_meta( $post_id, '_bv_featured', empty( $data['featured'] ) ? '' : '1' );
		$gallery = isset( $data['gallery'] ) ? implode( ',', array_filter( array_map( 'absint', explode( ',', $data['gallery'] ) ) ) ) : '';
		update_post_meta( $post_id, '_bv_gallery', $gallery );
	} elseif ( 'bv_testimonial' === $type ) {
		update_post_meta( $post_id, '_bv_role', isset( $data['role'] ) ? sanitize_text_field( $data['role'] ) : '' );
		update_post_meta( $post_id, '_bv_location', isset( $data['location'] ) ? sanitize_text_field( $data['location'] ) : '' );
		update_post_meta( $post_id, '_bv_rating', isset( $data['rating'] ) ? max( 1, min( 5, absint( $data['rating'] ) ) ) : 5 );
	}
}
add_action( 'save_post', 'bv_save_meta' );

/**
 * Collection image field (add form).
 */
function bv_term_image_add_field() {
	wp_nonce_field( 'bv_term_image', 'bv_term_nonce' );
	?>
	<div class="form-field bv-term-image">
		<label><?php esc_html_e( 'Collection image', 'bhama-vision' ); ?></label>
		<div class="bv-term-image__preview"></div>
		<input type="hidden" name="bv_term_image" class="bv-term-image__input" value="">
		<button type="button" class="button bv-term-image__select"><?php esc_html_e( 'Select image', 'bhama-vision' ); ?></button>
		<button type="button" class="button-link bv-term-image__remove" hidden><?php esc_html_e( 'Remove', 'bhama-vision' ); ?></button>
		<p><?php esc_html_e( 'Shown on the homepage collections grid and the collection banner. Portrait images work best.', 'bhama-vision' ); ?></p>
	</div>
	<?php
}
add_action( 'bv_product_cat_add_form_fields', 'bv_term_image_add_field' );

/**
 * Collection image field (edit form).
 *
 * @param WP_Term $term Term.
 */
function bv_term_image_edit_field( $term ) {
	$id  = (int) get_term_meta( $term->term_id, '_bv_image', true );
	$src = $id ? wp_get_attachment_image_url( $id, 'medium' ) : '';
	wp_nonce_field( 'bv_term_image', 'bv_term_nonce' );
	?>
	<tr class="form-field bv-term-image">
		<th scope="row"><label><?php esc_html_e( 'Collection image', 'bhama-vision' ); ?></label></th>
		<td>
			<div class="bv-term-image__preview"><?php echo $src ? '<img src="' . esc_url( $src ) . '" alt="">' : ''; ?></div>
			<input type="hidden" name="bv_term_image" class="bv-term-image__input" value="<?php echo esc_attr( $id ? $id : '' ); ?>">
			<button type="button" class="button bv-term-image__select"><?php esc_html_e( 'Select image', 'bhama-vision' ); ?></button>
			<button type="button" class="button-link bv-term-image__remove" <?php echo $id ? '' : 'hidden'; ?>><?php esc_html_e( 'Remove', 'bhama-vision' ); ?></button>
			<p class="description"><?php esc_html_e( 'Shown on the homepage collections grid and the collection banner. Portrait images work best.', 'bhama-vision' ); ?></p>
		</td>
	</tr>
	<?php
}
add_action( 'bv_product_cat_edit_form_fields', 'bv_term_image_edit_field' );

/**
 * Save collection image.
 *
 * @param int $term_id Term ID.
 */
function bv_save_term_image( $term_id ) {
	if ( ! isset( $_POST['bv_term_nonce'] ) || ! wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['bv_term_nonce'] ) ), 'bv_term_image' ) ) {
		return;
	}
	if ( ! current_user_can( 'manage_categories' ) ) {
		return;
	}
	$id = isset( $_POST['bv_term_image'] ) ? absint( $_POST['bv_term_image'] ) : 0;
	if ( $id ) {
		update_term_meta( $term_id, '_bv_image', $id );
	} else {
		delete_term_meta( $term_id, '_bv_image' );
	}
}
add_action( 'created_bv_product_cat', 'bv_save_term_image' );
add_action( 'edited_bv_product_cat', 'bv_save_term_image' );

/**
 * Admin assets for gallery & term image pickers.
 *
 * @param string $hook Admin page hook.
 */
function bv_admin_assets( $hook ) {
	$screen = get_current_screen();
	if ( ! $screen ) {
		return;
	}
	$is_product = in_array( $hook, array( 'post.php', 'post-new.php' ), true ) && 'bv_product' === $screen->post_type;
	$is_term    = 'bv_product_cat' === $screen->taxonomy;
	if ( $is_product || $is_term ) {
		wp_enqueue_media();
		wp_enqueue_script( 'bv-admin', BV_URI . '/assets/js/admin.js', array( 'jquery', 'jquery-ui-sortable' ), BV_VERSION, true );
		wp_localize_script(
			'bv-admin',
			'bvAdmin',
			array(
				'galleryTitle' => __( 'Product gallery', 'bhama-vision' ),
				'imageTitle'   => __( 'Collection image', 'bhama-vision' ),
				'button'       => __( 'Use these images', 'bhama-vision' ),
			)
		);
	}
	wp_enqueue_style( 'bv-admin', BV_URI . '/assets/css/admin.css', array(), BV_VERSION );
}
add_action( 'admin_enqueue_scripts', 'bv_admin_assets' );
