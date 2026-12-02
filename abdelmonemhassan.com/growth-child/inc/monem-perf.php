<?php
/**
 * Abdelmonem Hassan: front-end speed.
 *
 * Changes made in Theme Options (Redux) clear the page cache, so they reach visitors straight away.
 * (The title banner image itself is set in Theme Options; its file was recompressed from 483 KB to a light WebP.)
 *
 * @package growth-child
 */

defined( 'ABSPATH' ) || exit;

add_action(
	'update_option_growth_opt',
	function () {
		if ( function_exists( 'rocket_clean_domain' ) ) {
			rocket_clean_domain();
		}
	}
);

/*
 * Growth Core asks for growth/assets/css/font-awesome-5-pro.css, a file the theme never shipped, so every page made a
 * failing stylesheet request. The icons come from the theme's font-awesome-5.min.css. Skip the request while the file is
 * missing; the Elementor editor keeps its own handling.
 */
add_action(
	'wp_enqueue_scripts',
	function () {
		if ( file_exists( get_theme_file_path( '/assets/css/font-awesome-5-pro.css' ) ) ) {
			return;
		}
		if ( class_exists( 'Elementor\Plugin' ) && \Elementor\Plugin::$instance->preview->is_preview_mode() ) {
			return;
		}
		wp_dequeue_style( 'font-awesome-5-pro' );
	},
	999
);

/*
 * Hero particles. WP Rocket's "Delay JavaScript execution" holds every script until the visitor moves, scrolls or taps,
 * and Growth Core starts the particles from Elementor's front-end scripts, so the effect only appeared after an
 * interaction. Let the small particle library load normally and start each particle section as soon as the page is
 * ready; everything else stays delayed. Removing `particle-active` afterwards stops Growth Core starting it a second
 * time once Elementor's scripts run (that class is only used as a switch; no styles depend on it).
 */
add_filter(
	'rocket_delay_js_exclusions',
	function ( $exclusions ) {
		$exclusions[] = 'growthcore/assets/js/particle-min.js';
		$exclusions[] = 'monemParticles';
		return $exclusions;
	}
);

add_action(
	'wp_footer',
	function () {
		if ( ! wp_script_is( 'particle', 'done' ) ) {
			return;
		}
		if ( class_exists( 'Elementor\Plugin' ) && \Elementor\Plugin::$instance->preview->is_preview_mode() ) {
			return;
		}
		?>
<script id="monem-particles">/* monemParticles */(function(){function s(){if(typeof window.particlesJS!=='function'){return;}document.querySelectorAll('.particle-active[data-particle][id]').forEach(function(el){if(el.querySelector('.particles-js-canvas-el')){return;}try{window.particlesJS(el.id,JSON.parse(el.getAttribute('data-particle')));el.classList.remove('particle-active');}catch(e){}});}if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',s);}else{s();}})();</script>
		<?php
	},
	100
);
