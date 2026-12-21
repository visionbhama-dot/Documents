<?php
/**
 * Structured data (JSON-LD) for local SEO and products, plus a meta description.
 *
 * @package Bhama_Vision
 */

defined( 'ABSPATH' ) || exit;

/**
 * Whether a known SEO plugin is active (they print their own meta/schema).
 *
 * @return bool
 */
function bv_seo_plugin_active() {
	return defined( 'WPSEO_VERSION' ) || defined( 'RANK_MATH_VERSION' ) || defined( 'AIOSEO_VERSION' ) || class_exists( 'SeoPress_Core' );
}

/**
 * Print JSON-LD.
 */
function bv_schema() {
	$graph = array();

	if ( is_front_page() ) {
		$business = array(
			'@type'     => array( 'ClothingStore', 'LocalBusiness' ),
			'@id'       => home_url( '/#business' ),
			'name'      => bv_opt( 'business_name' ),
			'url'       => home_url( '/' ),
			'telephone' => str_replace( 'tel:', '', bv_tel( bv_opt( 'phone' ) ) ),
			'address'   => array(
				'@type'           => 'PostalAddress',
				'streetAddress'   => 'Shop No 280, Vardhman Plus Citi Mall, Dwarka Phase 1, Sector 23',
				'addressLocality' => 'New Delhi',
				'addressRegion'   => 'Delhi',
				'postalCode'      => '110077',
				'addressCountry'  => 'IN',
			),
		);
		// If the address was edited in the Customizer, use the free-text version.
		if ( bv_opt( 'address' ) !== bv_defaults()['address'] ) {
			$business['address'] = wp_strip_all_tags( bv_opt( 'address' ) );
		}
		if ( has_custom_logo() ) {
			$business['logo'] = wp_get_attachment_image_url( get_theme_mod( 'custom_logo' ), 'full' );
		}
		$business['image'] = bv_opt( 'hero_1_image' );
		if ( is_email( bv_opt( 'email' ) ) ) {
			$business['email'] = bv_opt( 'email' );
		}
		$same_as = array_values( bv_social_links() );
		if ( $same_as ) {
			$business['sameAs'] = $same_as;
		}
		$graph[] = $business;
	}

	if ( is_singular( 'bv_product' ) ) {
		$product = array(
			'@type'       => 'Product',
			'name'        => get_the_title(),
			'description' => wp_strip_all_tags( get_the_excerpt() ),
			'url'         => get_permalink(),
			'brand'       => array(
				'@type' => 'Brand',
				'name'  => bv_opt( 'business_name' ),
			),
		);
		if ( has_post_thumbnail() ) {
			$product['image'] = get_the_post_thumbnail_url( null, 'full' );
		}
		if ( bv_product_meta( 'code' ) ) {
			$product['sku'] = bv_product_meta( 'code' );
		}
		if ( bv_product_meta( 'fabric' ) ) {
			$product['material'] = bv_product_meta( 'fabric' );
		}
		$graph[] = $product;
	}

	if ( ! $graph ) {
		return;
	}

	echo '<script type="application/ld+json">' . wp_json_encode(
		array(
			'@context' => 'https://schema.org',
			'@graph'   => $graph,
		),
		JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE
	) . '</script>' . "\n";
}

/**
 * Meta description (skipped when an SEO plugin is active).
 */
function bv_meta_description() {
	if ( bv_seo_plugin_active() ) {
		return;
	}
	$desc = '';
	if ( is_front_page() ) {
		$desc = get_bloginfo( 'description' ) ? get_bloginfo( 'description' ) : bv_opt( 'footer_about' );
	} elseif ( is_singular() ) {
		$post = get_queried_object();
		$desc = has_excerpt( $post ) ? get_the_excerpt( $post ) : wp_trim_words( wp_strip_all_tags( strip_shortcodes( $post->post_content ) ), 28, '' );
	} elseif ( is_tax() || is_category() || is_tag() ) {
		$desc = term_description();
	}
	$desc = trim( wp_strip_all_tags( $desc ) );
	if ( $desc ) {
		echo '<meta name="description" content="' . esc_attr( wp_html_excerpt( $desc, 160, '' ) ) . '">' . "\n";
	}
}

add_action(
	'wp_head',
	function () {
		bv_meta_description();
		if ( ! bv_seo_plugin_active() ) {
			bv_schema();
		}
	},
	5
);
