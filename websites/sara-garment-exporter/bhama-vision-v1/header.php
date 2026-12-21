<?php
/**
 * Site header.
 *
 * @package Bhama_Vision
 */

$bv_phone = bv_opt( 'phone' );
$bv_email = bv_opt( 'email' );
?><!doctype html>
<html <?php language_attributes(); ?>>
<head>
	<meta charset="<?php bloginfo( 'charset' ); ?>">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<link rel="profile" href="https://gmpg.org/xfn/11">
	<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<a class="skip-link screen-reader-text" href="#primary"><?php esc_html_e( 'Skip to content', 'bhama-vision' ); ?></a>

<div class="bv-site-head">
<?php if ( bv_opt( 'show_topbar' ) ) : ?>
<div class="bv-topbar">
	<div class="bv-container bv-topbar__inner">
		<div class="bv-topbar__info">
			<?php if ( bv_opt( 'address' ) ) : ?>
				<span class="bv-topbar__item bv-topbar__address"><?php bv_the_icon( 'map', 15 ); ?> <?php echo esc_html( wp_trim_words( wp_strip_all_tags( bv_opt( 'address' ) ), 9, '…' ) ); ?></span>
			<?php endif; ?>
			<?php if ( bv_opt( 'hours' ) ) : ?>
				<span class="bv-topbar__item"><?php bv_the_icon( 'clock', 15 ); ?> <?php echo esc_html( bv_opt( 'hours' ) ); ?></span>
			<?php endif; ?>
		</div>
		<div class="bv-topbar__info">
			<?php if ( $bv_phone ) : ?>
				<a class="bv-topbar__item" href="<?php echo esc_url( bv_tel( $bv_phone ), array( 'tel' ) ); ?>"><?php bv_the_icon( 'phone', 15 ); ?> <?php echo esc_html( $bv_phone ); ?></a>
			<?php endif; ?>
			<?php if ( $bv_email ) : ?>
				<a class="bv-topbar__item" href="<?php echo esc_url( 'mailto:' . $bv_email ); ?>"><?php bv_the_icon( 'mail', 15 ); ?> <?php echo esc_html( $bv_email ); ?></a>
			<?php endif; ?>
			<?php foreach ( bv_social_links() as $bv_net => $bv_link ) : ?>
				<a class="bv-topbar__social" href="<?php echo esc_url( $bv_link ); ?>" target="_blank" rel="noopener" aria-label="<?php echo esc_attr( ucfirst( $bv_net ) ); ?>"><?php bv_the_icon( $bv_net, 14 ); ?></a>
			<?php endforeach; ?>
		</div>
	</div>
</div>
<?php endif; ?>

<header class="bv-header" id="masthead">
	<div class="bv-container bv-header__inner">
		<div class="bv-brand">
			<?php if ( has_custom_logo() ) : ?>
				<?php the_custom_logo(); ?>
			<?php else : ?>
				<a class="bv-logo-text" href="<?php echo esc_url( home_url( '/' ) ); ?>" rel="home">
					<span class="bv-logo-text__main"><?php echo esc_html( bv_opt( 'logo_text' ) ? bv_opt( 'logo_text' ) : get_bloginfo( 'name' ) ); ?></span>
					<?php if ( bv_opt( 'logo_subtext' ) ) : ?>
						<span class="bv-logo-text__sub"><?php echo esc_html( bv_opt( 'logo_subtext' ) ); ?></span>
					<?php endif; ?>
				</a>
			<?php endif; ?>
		</div>

		<nav class="bv-nav" id="site-navigation" aria-label="<?php esc_attr_e( 'Primary', 'bhama-vision' ); ?>">
			<div class="bv-nav__head">
				<span class="bv-nav__title"><?php esc_html_e( 'Menu', 'bhama-vision' ); ?></span>
				<button class="bv-nav__close" type="button" aria-label="<?php esc_attr_e( 'Close menu', 'bhama-vision' ); ?>"><?php bv_the_icon( 'close', 22 ); ?></button>
			</div>
			<?php
			wp_nav_menu(
				array(
					'theme_location' => 'primary',
					'menu_class'     => 'bv-menu',
					'container'      => false,
					'fallback_cb'    => 'bv_menu_fallback',
					'depth'          => 3,
				)
			);
			?>
			<div class="bv-nav__contact">
				<?php if ( $bv_phone ) : ?>
					<a href="<?php echo esc_url( bv_tel( $bv_phone ), array( 'tel' ) ); ?>"><?php bv_the_icon( 'phone', 18 ); ?> <?php echo esc_html( $bv_phone ); ?></a>
				<?php endif; ?>
				<?php if ( bv_whatsapp_url() ) : ?>
					<a href="<?php echo esc_url( bv_whatsapp_url() ); ?>" target="_blank" rel="noopener"><?php bv_the_icon( 'whatsapp', 18 ); ?> <?php esc_html_e( 'WhatsApp us', 'bhama-vision' ); ?></a>
				<?php endif; ?>
			</div>
		</nav>

		<div class="bv-header__actions">
			<button class="bv-search-toggle" type="button" aria-label="<?php esc_attr_e( 'Search', 'bhama-vision' ); ?>" aria-expanded="false" aria-controls="bv-search"><?php bv_the_icon( 'search', 20 ); ?></button>
			<?php if ( bv_opt( 'header_cta_label' ) ) : ?>
				<a class="bv-btn bv-btn--primary bv-btn--sm bv-header__cta" href="<?php echo esc_url( bv_url( bv_opt( 'header_cta_url' ) ) ); ?>"><?php echo esc_html( bv_opt( 'header_cta_label' ) ); ?></a>
			<?php endif; ?>
			<button class="bv-burger" type="button" aria-label="<?php esc_attr_e( 'Open menu', 'bhama-vision' ); ?>" aria-expanded="false" aria-controls="site-navigation"><span></span><span></span><span></span></button>
		</div>
	</div>
	<div class="bv-search" id="bv-search" hidden>
		<div class="bv-container"><?php get_search_form(); ?></div>
	</div>
</header>
</div>
<div class="bv-overlay" hidden></div>
