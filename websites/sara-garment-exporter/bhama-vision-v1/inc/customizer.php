<?php
/**
 * Customizer: every homepage section, contact details, colours and footer.
 *
 * Appearance > Customize > "Bhama Vision Theme Options".
 *
 * @package Bhama_Vision
 */

defined( 'ABSPATH' ) || exit;

/**
 * Sanitize checkbox.
 *
 * @param mixed $value Value.
 * @return bool
 */
function bv_sanitize_checkbox( $value ) {
	return (bool) $value;
}

/**
 * Sanitize a link: absolute URL, site-relative path or #anchor.
 *
 * @param string $value Value.
 * @return string
 */
function bv_sanitize_link( $value ) {
	$value = trim( (string) $value );
	if ( '' === $value ) {
		return '';
	}
	if ( preg_match( '/^#[A-Za-z0-9_-]*$/', $value ) ) {
		return $value;
	}
	if ( 0 === strpos( $value, '/' ) && 0 !== strpos( $value, '//' ) ) {
		return preg_replace( '/[^A-Za-z0-9\/\-_.~#?=&%+]/', '', $value );
	}
	return esc_url_raw( $value );
}

/**
 * Sanitize icon choice.
 *
 * @param string $value Value.
 * @return string
 */
function bv_sanitize_icon( $value ) {
	return array_key_exists( $value, bv_icon_choices() ) ? $value : 'check';
}

/**
 * Sanitize the product source select.
 *
 * @param string $value Value.
 * @return string
 */
function bv_sanitize_source( $value ) {
	return in_array( $value, array( 'featured', 'latest' ), true ) ? $value : 'featured';
}

/**
 * Sanitize multi-line plain text.
 *
 * @param string $value Value.
 * @return string
 */
function bv_sanitize_lines( $value ) {
	return sanitize_textarea_field( $value );
}

/**
 * Homepage section definitions: id => [title, partial selector, fields].
 * Field: key => [type, label, (choices)].
 *
 * @return array
 */
function bv_customizer_sections() {
	$icons = bv_icon_choices();

	$hero = array(
		'hero_enable'   => array( 'checkbox', __( 'Show hero slider', 'bhama-vision' ) ),
		'hero_autoplay' => array( 'checkbox', __( 'Autoplay slides', 'bhama-vision' ) ),
	);
	for ( $i = 1; $i <= 3; $i++ ) {
		/* translators: %d: slide number. */
		$n                            = sprintf( __( 'Slide %d', 'bhama-vision' ), $i );
		$hero[ "hero_{$i}_image" ]       = array( 'image', $n . ': ' . __( 'background image (1920×1080 recommended)', 'bhama-vision' ) );
		$hero[ "hero_{$i}_eyebrow" ]     = array( 'text', $n . ': ' . __( 'small label', 'bhama-vision' ) );
		$hero[ "hero_{$i}_title" ]       = array( 'text', $n . ': ' . __( 'heading', 'bhama-vision' ) );
		$hero[ "hero_{$i}_text" ]        = array( 'textarea', $n . ': ' . __( 'text', 'bhama-vision' ) );
		$hero[ "hero_{$i}_btn1_label" ]  = array( 'text', $n . ': ' . __( 'button 1 label', 'bhama-vision' ) );
		$hero[ "hero_{$i}_btn1_url" ]    = array( 'link', $n . ': ' . __( 'button 1 link', 'bhama-vision' ) );
		$hero[ "hero_{$i}_btn2_label" ]  = array( 'text', $n . ': ' . __( 'button 2 label', 'bhama-vision' ) );
		$hero[ "hero_{$i}_btn2_url" ]    = array( 'link', $n . ': ' . __( 'button 2 link', 'bhama-vision' ) );
	}

	$hl = array( 'hl_enable' => array( 'checkbox', __( 'Show highlights strip', 'bhama-vision' ) ) );
	for ( $i = 1; $i <= 4; $i++ ) {
		/* translators: %d: item number. */
		$n                    = sprintf( __( 'Item %d', 'bhama-vision' ), $i );
		$hl[ "hl_{$i}_icon" ]  = array( 'select', $n . ': ' . __( 'icon', 'bhama-vision' ), $icons );
		$hl[ "hl_{$i}_title" ] = array( 'text', $n . ': ' . __( 'title', 'bhama-vision' ) );
		$hl[ "hl_{$i}_text" ]  = array( 'text', $n . ': ' . __( 'text', 'bhama-vision' ) );
	}

	$stats = array(
		'stats_enable' => array( 'checkbox', __( 'Show statistics band', 'bhama-vision' ) ),
		'stats_image'  => array( 'image', __( 'Background image', 'bhama-vision' ) ),
	);
	for ( $i = 1; $i <= 4; $i++ ) {
		/* translators: %d: stat number. */
		$n                         = sprintf( __( 'Stat %d', 'bhama-vision' ), $i );
		$stats[ "stat_{$i}_number" ] = array( 'text', $n . ': ' . __( 'number (digits only)', 'bhama-vision' ) );
		$stats[ "stat_{$i}_suffix" ] = array( 'text', $n . ': ' . __( 'suffix (e.g. + or %)', 'bhama-vision' ) );
		$stats[ "stat_{$i}_label" ]  = array( 'text', $n . ': ' . __( 'label', 'bhama-vision' ) );
	}

	$why = array(
		'why_enable'  => array( 'checkbox', __( 'Show "Why choose us"', 'bhama-vision' ) ),
		'why_eyebrow' => array( 'text', __( 'Small label', 'bhama-vision' ) ),
		'why_title'   => array( 'text', __( 'Heading', 'bhama-vision' ) ),
		'why_text'    => array( 'textarea', __( 'Intro text', 'bhama-vision' ) ),
	);
	for ( $i = 1; $i <= 6; $i++ ) {
		/* translators: %d: feature number. */
		$n                      = sprintf( __( 'Feature %d', 'bhama-vision' ), $i );
		$why[ "why_{$i}_icon" ]  = array( 'select', $n . ': ' . __( 'icon', 'bhama-vision' ), $icons );
		$why[ "why_{$i}_title" ] = array( 'text', $n . ': ' . __( 'title', 'bhama-vision' ) );
		$why[ "why_{$i}_text" ]  = array( 'textarea', $n . ': ' . __( 'text', 'bhama-vision' ) );
	}

	$process = array(
		'process_enable'  => array( 'checkbox', __( 'Show process section', 'bhama-vision' ) ),
		'process_eyebrow' => array( 'text', __( 'Small label', 'bhama-vision' ) ),
		'process_title'   => array( 'text', __( 'Heading', 'bhama-vision' ) ),
	);
	for ( $i = 1; $i <= 4; $i++ ) {
		/* translators: %d: step number. */
		$n                              = sprintf( __( 'Step %d', 'bhama-vision' ), $i );
		$process[ "process_{$i}_title" ] = array( 'text', $n . ': ' . __( 'title', 'bhama-vision' ) );
		$process[ "process_{$i}_text" ]  = array( 'textarea', $n . ': ' . __( 'text', 'bhama-vision' ) );
	}

	$gallery = array(
		'gallery_enable'  => array( 'checkbox', __( 'Show gallery', 'bhama-vision' ) ),
		'gallery_eyebrow' => array( 'text', __( 'Small label', 'bhama-vision' ) ),
		'gallery_title'   => array( 'text', __( 'Heading', 'bhama-vision' ) ),
	);
	for ( $i = 1; $i <= 6; $i++ ) {
		/* translators: %d: image number. */
		$gallery[ "gallery_{$i}" ] = array( 'image', sprintf( __( 'Image %d', 'bhama-vision' ), $i ) );
	}

	return array(
		'hero'         => array( __( 'Home: Hero Slider', 'bhama-vision' ), '#hero', $hero ),
		'highlights'   => array( __( 'Home: Highlights Strip', 'bhama-vision' ), '#highlights', $hl ),
		'about'        => array(
			__( 'Home: About', 'bhama-vision' ),
			'#about',
			array(
				'about_enable'       => array( 'checkbox', __( 'Show about section', 'bhama-vision' ) ),
				'about_image_1'      => array( 'image', __( 'Main image', 'bhama-vision' ) ),
				'about_image_2'      => array( 'image', __( 'Second image', 'bhama-vision' ) ),
				'about_eyebrow'      => array( 'text', __( 'Small label', 'bhama-vision' ) ),
				'about_title'        => array( 'text', __( 'Heading', 'bhama-vision' ) ),
				'about_text'         => array( 'textarea', __( 'Text', 'bhama-vision' ) ),
				'about_points'       => array( 'lines', __( 'Bullet points (one per line)', 'bhama-vision' ) ),
				'about_badge_number' => array( 'text', __( 'Badge number', 'bhama-vision' ) ),
				'about_badge_label'  => array( 'text', __( 'Badge label', 'bhama-vision' ) ),
				'about_btn_label'    => array( 'text', __( 'Button label', 'bhama-vision' ) ),
				'about_btn_url'      => array( 'link', __( 'Button link', 'bhama-vision' ) ),
			),
		),
		'collections'  => array(
			__( 'Home: Collections', 'bhama-vision' ),
			'#collections',
			array(
				'cats_enable'  => array( 'checkbox', __( 'Show collections grid', 'bhama-vision' ) ),
				'cats_eyebrow' => array( 'text', __( 'Small label', 'bhama-vision' ) ),
				'cats_title'   => array( 'text', __( 'Heading', 'bhama-vision' ) ),
				'cats_text'    => array( 'textarea', __( 'Intro text', 'bhama-vision' ) ),
				'cats_count'   => array( 'number', __( 'Number of collections to show', 'bhama-vision' ) ),
			),
			__( 'Collections come from Products > Collections. Set each collection\'s image there.', 'bhama-vision' ),
		),
		'products'     => array(
			__( 'Home: Featured Products', 'bhama-vision' ),
			'#products',
			array(
				'prod_enable'  => array( 'checkbox', __( 'Show featured products', 'bhama-vision' ) ),
				'prod_eyebrow' => array( 'text', __( 'Small label', 'bhama-vision' ) ),
				'prod_title'   => array( 'text', __( 'Heading', 'bhama-vision' ) ),
				'prod_text'    => array( 'textarea', __( 'Intro text', 'bhama-vision' ) ),
				'prod_count'   => array( 'number', __( 'Number of products', 'bhama-vision' ) ),
				'prod_source'  => array(
					'select',
					__( 'Which products', 'bhama-vision' ),
					array(
						'featured' => __( 'Products marked "Featured"', 'bhama-vision' ),
						'latest'   => __( 'Latest products', 'bhama-vision' ),
					),
				),
			),
		),
		'stats'        => array( __( 'Home: Statistics', 'bhama-vision' ), '#stats', $stats ),
		'why'          => array( __( 'Home: Why Choose Us', 'bhama-vision' ), '#why-us', $why ),
		'process'      => array( __( 'Home: Process', 'bhama-vision' ), '#process', $process ),
		'gallery'      => array( __( 'Home: Gallery', 'bhama-vision' ), '#gallery', $gallery ),
		'testimonials' => array(
			__( 'Home: Testimonials', 'bhama-vision' ),
			'#testimonials',
			array(
				'testi_enable'  => array( 'checkbox', __( 'Show testimonials', 'bhama-vision' ) ),
				'testi_eyebrow' => array( 'text', __( 'Small label', 'bhama-vision' ) ),
				'testi_title'   => array( 'text', __( 'Heading', 'bhama-vision' ) ),
			),
			__( 'Add or edit testimonials under Testimonials in the dashboard menu.', 'bhama-vision' ),
		),
		'cta'          => array(
			__( 'Home: Call to Action', 'bhama-vision' ),
			'#cta',
			array(
				'cta_enable'    => array( 'checkbox', __( 'Show call-to-action band', 'bhama-vision' ) ),
				'cta_image'     => array( 'image', __( 'Background image', 'bhama-vision' ) ),
				'cta_title'     => array( 'text', __( 'Heading', 'bhama-vision' ) ),
				'cta_text'      => array( 'textarea', __( 'Text', 'bhama-vision' ) ),
				'cta_btn_label' => array( 'text', __( 'Button label', 'bhama-vision' ) ),
				'cta_btn_url'   => array( 'link', __( 'Button link', 'bhama-vision' ) ),
			),
		),
		'blog'         => array(
			__( 'Home: Latest Posts', 'bhama-vision' ),
			'#journal',
			array(
				'blog_enable'  => array( 'checkbox', __( 'Show latest blog posts', 'bhama-vision' ) ),
				'blog_eyebrow' => array( 'text', __( 'Small label', 'bhama-vision' ) ),
				'blog_title'   => array( 'text', __( 'Heading', 'bhama-vision' ) ),
			),
		),
		'contact'      => array(
			__( 'Home: Contact & Enquiry', 'bhama-vision' ),
			'#contact',
			array(
				'contact_enable'  => array( 'checkbox', __( 'Show contact section', 'bhama-vision' ) ),
				'contact_eyebrow' => array( 'text', __( 'Small label', 'bhama-vision' ) ),
				'contact_title'   => array( 'text', __( 'Heading', 'bhama-vision' ) ),
				'contact_text'    => array( 'textarea', __( 'Text', 'bhama-vision' ) ),
				'show_map'        => array( 'checkbox', __( 'Show Google map', 'bhama-vision' ) ),
			),
		),
	);
}

/**
 * Non-homepage sections (full refresh).
 *
 * @return array
 */
function bv_customizer_general_sections() {
	return array(
		'brand'   => array(
			__( 'Header & Colours', 'bhama-vision' ),
			array(
				'logo_text'         => array( 'text', __( 'Text logo (used when no logo image is set)', 'bhama-vision' ) ),
				'logo_subtext'      => array( 'text', __( 'Text logo: second line', 'bhama-vision' ) ),
				'color_primary'     => array( 'color', __( 'Primary colour', 'bhama-vision' ) ),
				'color_accent'      => array( 'color', __( 'Accent (gold) colour', 'bhama-vision' ) ),
				'color_dark'        => array( 'color', __( 'Dark colour (footer, text)', 'bhama-vision' ) ),
				'color_light'       => array( 'color', __( 'Light background colour', 'bhama-vision' ) ),
				'show_topbar'       => array( 'checkbox', __( 'Show top contact bar', 'bhama-vision' ) ),
				'header_cta_label'  => array( 'text', __( 'Header button label', 'bhama-vision' ) ),
				'header_cta_url'    => array( 'link', __( 'Header button link (#enquiry opens the quote form)', 'bhama-vision' ) ),
				'show_whatsapp_btn' => array( 'checkbox', __( 'Show floating WhatsApp button', 'bhama-vision' ) ),
			),
			__( 'Upload your logo in "Site Identity". Upload the default inner-page banner in "Header Image".', 'bhama-vision' ),
		),
		'contact' => array(
			__( 'Business & Contact Details', 'bhama-vision' ),
			array(
				'business_name'    => array( 'text', __( 'Business name', 'bhama-vision' ) ),
				'address'          => array( 'textarea', __( 'Address', 'bhama-vision' ) ),
				'phone'            => array( 'text', __( 'Phone', 'bhama-vision' ) ),
				'phone_2'          => array( 'text', __( 'Second phone (optional)', 'bhama-vision' ) ),
				'whatsapp'         => array( 'text', __( 'WhatsApp number with country code, digits only (e.g. 919810980269)', 'bhama-vision' ) ),
				'whatsapp_message' => array( 'textarea', __( 'Default WhatsApp message', 'bhama-vision' ) ),
				'email'            => array( 'email', __( 'Email (shown on the site)', 'bhama-vision' ) ),
				'enquiry_email'    => array( 'email', __( 'Send enquiry notifications to (defaults to the email above, then the admin email)', 'bhama-vision' ) ),
				'hours'            => array( 'text', __( 'Opening hours (e.g. Mon–Sat, 10:30 AM – 8:00 PM)', 'bhama-vision' ) ),
				'map_query'        => array( 'text', __( 'Google Maps location (address or place name)', 'bhama-vision' ) ),
				'social_facebook'  => array( 'url', __( 'Facebook URL', 'bhama-vision' ) ),
				'social_instagram' => array( 'url', __( 'Instagram URL', 'bhama-vision' ) ),
				'social_linkedin'  => array( 'url', __( 'LinkedIn URL', 'bhama-vision' ) ),
				'social_youtube'   => array( 'url', __( 'YouTube URL', 'bhama-vision' ) ),
				'social_x'         => array( 'url', __( 'X (Twitter) URL', 'bhama-vision' ) ),
			),
		),
		'footer'  => array(
			__( 'Footer', 'bhama-vision' ),
			array(
				'footer_about'     => array( 'textarea', __( 'Footer about text', 'bhama-vision' ) ),
				'footer_copyright' => array( 'text', __( 'Copyright text ({year} = current year)', 'bhama-vision' ) ),
				'footer_credit'    => array( 'text', __( 'Credit text (leave empty to hide)', 'bhama-vision' ) ),
			),
		),
	);
}

/**
 * Add one field.
 *
 * @param WP_Customize_Manager $wp_customize Manager.
 * @param string               $section      Section id.
 * @param string               $key          Setting key.
 * @param array                $field        Field definition.
 * @param string               $transport    Transport.
 */
function bv_customizer_add_field( $wp_customize, $section, $key, $field, $transport ) {
	$defaults = bv_defaults();
	$type     = $field[0];
	$sanitize = array(
		'text'     => 'sanitize_text_field',
		'textarea' => 'wp_kses_post',
		'lines'    => 'bv_sanitize_lines',
		'link'     => 'bv_sanitize_link',
		'url'      => 'esc_url_raw',
		'email'    => 'sanitize_email',
		'image'    => 'esc_url_raw',
		'color'    => 'sanitize_hex_color',
		'checkbox' => 'bv_sanitize_checkbox',
		'number'   => 'absint',
		'select'   => 'sanitize_key',
	);
	$callback = $sanitize[ $type ];
	if ( 'select' === $type ) {
		$callback = isset( $field[2]['featured'] ) ? 'bv_sanitize_source' : 'bv_sanitize_icon';
	}

	$wp_customize->add_setting(
		$key,
		array(
			'default'           => isset( $defaults[ $key ] ) ? $defaults[ $key ] : '',
			'sanitize_callback' => $callback,
			'transport'         => ( 'color' === $type ) ? 'refresh' : $transport,
		)
	);

	$args = array(
		'label'   => $field[1],
		'section' => 'bv_' . $section,
	);

	if ( 'image' === $type ) {
		$wp_customize->add_control( new WP_Customize_Image_Control( $wp_customize, $key, $args ) );
	} elseif ( 'color' === $type ) {
		$wp_customize->add_control( new WP_Customize_Color_Control( $wp_customize, $key, $args ) );
	} else {
		$control_types = array(
			'lines' => 'textarea',
			'link'  => 'text',
		);
		$args['type'] = isset( $control_types[ $type ] ) ? $control_types[ $type ] : $type;
		if ( 'select' === $type ) {
			$args['choices'] = $field[2];
		}
		if ( 'number' === $type ) {
			$args['input_attrs'] = array( 'min' => 1, 'max' => 24 );
		}
		if ( 'link' === $type ) {
			$args['description'] = __( 'Full URL, a path like /products/, or #section', 'bhama-vision' );
		}
		$wp_customize->add_control( $key, $args );
	}
}

/**
 * Register panel, sections, settings, controls and selective refresh partials.
 *
 * @param WP_Customize_Manager $wp_customize Manager.
 */
function bv_customize_register( $wp_customize ) {
	$wp_customize->add_panel(
		'bv_panel',
		array(
			'title'       => __( 'Bhama Vision Theme Options', 'bhama-vision' ),
			'description' => __( 'Edit every section of your website. Click the pencil icons in the preview to jump to a section.', 'bhama-vision' ),
			'priority'    => 20,
		)
	);

	$priority = 10;
	foreach ( bv_customizer_general_sections() as $id => $section ) {
		$wp_customize->add_section(
			'bv_' . $id,
			array(
				'title'       => $section[0],
				'panel'       => 'bv_panel',
				'priority'    => $priority++,
				'description' => isset( $section[2] ) ? $section[2] : '',
			)
		);
		foreach ( $section[1] as $key => $field ) {
			bv_customizer_add_field( $wp_customize, $id, $key, $field, 'refresh' );
		}
	}

	foreach ( bv_customizer_sections() as $id => $section ) {
		$wp_customize->add_section(
			'bv_' . $id,
			array(
				'title'       => $section[0],
				'panel'       => 'bv_panel',
				'priority'    => $priority++,
				'description' => isset( $section[3] ) ? $section[3] : '',
			)
		);
		foreach ( $section[2] as $key => $field ) {
			bv_customizer_add_field( $wp_customize, $id, $key, $field, 'postMessage' );
		}

		$part = $id;
		$wp_customize->selective_refresh->add_partial(
			'bv_partial_' . $id,
			array(
				'selector'            => $section[1],
				'settings'            => array_keys( $section[2] ),
				'container_inclusive' => true,
				'render_callback'     => function () use ( $part ) {
					get_template_part( 'template-parts/home/' . $part );
				},
				'fallback_refresh'    => true,
			)
		);
	}

	$wp_customize->get_setting( 'blogname' )->transport = 'refresh';
}
add_action( 'customize_register', 'bv_customize_register' );

/**
 * Placeholder kept in the Customizer preview for disabled sections so that
 * re-enabling them can re-render in place.
 *
 * @param string $id Element id.
 */
function bv_section_placeholder( $id ) {
	if ( is_customize_preview() ) {
		echo '<div id="' . esc_attr( $id ) . '" class="bv-placeholder" hidden></div>';
	}
}
