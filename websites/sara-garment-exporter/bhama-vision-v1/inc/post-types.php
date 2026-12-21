<?php
/**
 * Custom post types: Products, Testimonials, Enquiries. Taxonomy: Collections.
 *
 * @package Bhama_Vision
 */

defined( 'ABSPATH' ) || exit;

/**
 * Register post types and taxonomy.
 */
function bv_register_types() {
	register_post_type(
		'bv_product',
		array(
			'labels'       => array(
				'name'               => __( 'Products', 'bhama-vision' ),
				'singular_name'      => __( 'Product', 'bhama-vision' ),
				'add_new'            => __( 'Add Product', 'bhama-vision' ),
				'add_new_item'       => __( 'Add New Product', 'bhama-vision' ),
				'edit_item'          => __( 'Edit Product', 'bhama-vision' ),
				'new_item'           => __( 'New Product', 'bhama-vision' ),
				'view_item'          => __( 'View Product', 'bhama-vision' ),
				'search_items'       => __( 'Search Products', 'bhama-vision' ),
				'not_found'          => __( 'No products found', 'bhama-vision' ),
				'not_found_in_trash' => __( 'No products in Trash', 'bhama-vision' ),
				'all_items'          => __( 'All Products', 'bhama-vision' ),
				'featured_image'     => __( 'Main product image', 'bhama-vision' ),
				'set_featured_image' => __( 'Set main product image', 'bhama-vision' ),
				'menu_name'          => __( 'Products', 'bhama-vision' ),
			),
			'public'       => true,
			'has_archive'  => 'products',
			'rewrite'      => array( 'slug' => 'products', 'with_front' => false ),
			'menu_icon'    => 'dashicons-products',
			'menu_position' => 5,
			'show_in_rest' => true,
			'supports'     => array( 'title', 'editor', 'thumbnail', 'excerpt', 'page-attributes', 'revisions' ),
		)
	);

	register_taxonomy(
		'bv_product_cat',
		'bv_product',
		array(
			'labels'            => array(
				'name'          => __( 'Collections', 'bhama-vision' ),
				'singular_name' => __( 'Collection', 'bhama-vision' ),
				'add_new_item'  => __( 'Add New Collection', 'bhama-vision' ),
				'edit_item'     => __( 'Edit Collection', 'bhama-vision' ),
				'search_items'  => __( 'Search Collections', 'bhama-vision' ),
				'all_items'     => __( 'All Collections', 'bhama-vision' ),
				'menu_name'     => __( 'Collections', 'bhama-vision' ),
			),
			'hierarchical'      => true,
			'public'            => true,
			'show_admin_column' => true,
			'show_in_rest'      => true,
			'rewrite'           => array( 'slug' => 'collections', 'with_front' => false ),
		)
	);

	register_post_type(
		'bv_testimonial',
		array(
			'labels'              => array(
				'name'          => __( 'Testimonials', 'bhama-vision' ),
				'singular_name' => __( 'Testimonial', 'bhama-vision' ),
				'add_new'       => __( 'Add Testimonial', 'bhama-vision' ),
				'add_new_item'  => __( 'Add New Testimonial', 'bhama-vision' ),
				'edit_item'     => __( 'Edit Testimonial', 'bhama-vision' ),
				'all_items'     => __( 'All Testimonials', 'bhama-vision' ),
			),
			'public'              => false,
			'show_ui'             => true,
			'show_in_rest'        => true,
			'exclude_from_search' => true,
			'menu_icon'           => 'dashicons-format-quote',
			'menu_position'       => 6,
			'supports'            => array( 'title', 'editor', 'thumbnail', 'page-attributes' ),
		)
	);

	register_post_type(
		'bv_enquiry',
		array(
			'labels'              => array(
				'name'          => __( 'Enquiries', 'bhama-vision' ),
				'singular_name' => __( 'Enquiry', 'bhama-vision' ),
				'edit_item'     => __( 'View Enquiry', 'bhama-vision' ),
				'all_items'     => __( 'All Enquiries', 'bhama-vision' ),
				'not_found'     => __( 'No enquiries yet. Submissions from the website forms appear here.', 'bhama-vision' ),
			),
			'public'              => false,
			'show_ui'             => true,
			'exclude_from_search' => true,
			'menu_icon'           => 'dashicons-email-alt',
			'menu_position'       => 7,
			'supports'            => array( 'title' ),
			'capability_type'     => 'post',
			'capabilities'        => array( 'create_posts' => 'do_not_allow' ),
			'map_meta_cap'        => true,
		)
	);
}
add_action( 'init', 'bv_register_types' );

/**
 * Flush rewrite rules once after activation so /products/ works immediately.
 */
function bv_flush_rewrites() {
	bv_register_types();
	flush_rewrite_rules();
}
add_action( 'after_switch_theme', 'bv_flush_rewrites' );

/**
 * Product list columns.
 *
 * @param array $cols Columns.
 * @return array
 */
function bv_product_columns( $cols ) {
	$new = array();
	foreach ( $cols as $key => $label ) {
		if ( 'title' === $key ) {
			$new['bv_thumb'] = __( 'Image', 'bhama-vision' );
		}
		$new[ $key ] = $label;
		if ( 'title' === $key ) {
			$new['bv_code']     = __( 'Style Code', 'bhama-vision' );
			$new['bv_featured'] = __( 'Featured', 'bhama-vision' );
		}
	}
	return $new;
}
add_filter( 'manage_bv_product_posts_columns', 'bv_product_columns' );

/**
 * Product column values.
 *
 * @param string $col     Column.
 * @param int    $post_id Post ID.
 */
function bv_product_column_values( $col, $post_id ) {
	if ( 'bv_thumb' === $col ) {
		echo get_the_post_thumbnail( $post_id, array( 56, 56 ), array( 'style' => 'width:56px;height:56px;object-fit:cover;border-radius:4px' ) );
	} elseif ( 'bv_code' === $col ) {
		echo esc_html( bv_product_meta( 'code', $post_id ) );
	} elseif ( 'bv_featured' === $col ) {
		echo bv_product_meta( 'featured', $post_id ) ? '<span class="dashicons dashicons-star-filled" style="color:#c39a4a"></span>' : '&mdash;';
	}
}
add_action( 'manage_bv_product_posts_custom_column', 'bv_product_column_values', 10, 2 );

/**
 * Enquiry list columns.
 *
 * @param array $cols Columns.
 * @return array
 */
function bv_enquiry_columns( $cols ) {
	return array(
		'cb'         => $cols['cb'],
		'title'      => __( 'Name', 'bhama-vision' ),
		'bv_email'   => __( 'Email', 'bhama-vision' ),
		'bv_phone'   => __( 'Phone', 'bhama-vision' ),
		'bv_product' => __( 'Product / Subject', 'bhama-vision' ),
		'date'       => __( 'Received', 'bhama-vision' ),
	);
}
add_filter( 'manage_bv_enquiry_posts_columns', 'bv_enquiry_columns' );

/**
 * Enquiry column values.
 *
 * @param string $col     Column.
 * @param int    $post_id Post ID.
 */
function bv_enquiry_column_values( $col, $post_id ) {
	$map = array(
		'bv_email'   => 'email',
		'bv_phone'   => 'phone',
		'bv_product' => 'product',
	);
	if ( isset( $map[ $col ] ) ) {
		$value = (string) get_post_meta( $post_id, '_bv_' . $map[ $col ], true );
		if ( 'bv_email' === $col && $value ) {
			echo '<a href="' . esc_url( 'mailto:' . $value ) . '">' . esc_html( $value ) . '</a>';
		} else {
			echo esc_html( $value );
		}
	}
}
add_action( 'manage_bv_enquiry_posts_custom_column', 'bv_enquiry_column_values', 10, 2 );

/**
 * Unread enquiry count bubble in the admin menu.
 */
function bv_enquiry_menu_bubble() {
	global $menu;
	$count = (int) get_option( 'bv_unread_enquiries', 0 );
	if ( ! $count || ! is_array( $menu ) ) {
		return;
	}
	foreach ( $menu as $i => $item ) {
		if ( isset( $item[2] ) && 'edit.php?post_type=bv_enquiry' === $item[2] ) {
			$menu[ $i ][0] .= ' <span class="awaiting-mod"><span class="pending-count">' . $count . '</span></span>'; // phpcs:ignore WordPress.WP.GlobalVariablesOverride.Prohibited
		}
	}
}
add_action( 'admin_menu', 'bv_enquiry_menu_bubble', 99 );

/**
 * Reset unread count when the enquiries list is opened.
 */
function bv_enquiry_mark_read() {
	$screen = get_current_screen();
	if ( $screen && 'edit-bv_enquiry' === $screen->id ) {
		update_option( 'bv_unread_enquiries', 0, false );
	}
}
add_action( 'current_screen', 'bv_enquiry_mark_read' );
