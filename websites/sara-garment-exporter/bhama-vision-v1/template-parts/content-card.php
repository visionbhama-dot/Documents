<?php
/**
 * Blog post card.
 *
 * @package Bhama_Vision
 */

?>
<article id="post-<?php the_ID(); ?>" <?php post_class( 'bv-post-card bv-reveal' ); ?>>
	<a class="bv-post-card__media" href="<?php the_permalink(); ?>" tabindex="-1" aria-hidden="true">
		<?php if ( has_post_thumbnail() ) : ?>
			<?php the_post_thumbnail( 'bv-wide', array( 'loading' => 'lazy' ) ); ?>
		<?php else : ?>
			<img src="<?php echo esc_url( bv_demo_img( 'g-rack-prints.jpg' ) ); ?>" alt="" loading="lazy">
		<?php endif; ?>
	</a>
	<div class="bv-post-card__body">
		<div class="bv-post-card__meta">
			<span><?php bv_the_icon( 'calendar', 14 ); ?> <?php echo esc_html( get_the_date() ); ?></span>
			<?php
			$bv_cats = get_the_category();
			if ( $bv_cats ) :
				?>
				<span><?php echo esc_html( $bv_cats[0]->name ); ?></span>
			<?php endif; ?>
		</div>
		<h3 class="bv-post-card__title"><a href="<?php the_permalink(); ?>"><?php the_title(); ?></a></h3>
		<p class="bv-post-card__excerpt"><?php echo esc_html( wp_trim_words( get_the_excerpt(), 20 ) ); ?></p>
		<a class="bv-link" href="<?php the_permalink(); ?>"><?php esc_html_e( 'Read more', 'bhama-vision' ); ?> <?php bv_the_icon( 'arrow', 14 ); ?><span class="screen-reader-text"> <?php the_title(); ?></span></a>
	</div>
</article>
