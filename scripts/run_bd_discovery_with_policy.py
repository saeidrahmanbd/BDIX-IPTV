#!/usr/bin/env python3
"""Run Bangladesh/India/Pakistan discovery under the canonical IPTV policy.

Bangladesh channels of all genres are eligible. Indian and Pakistani candidates
are limited to Movies, Music and Entertainment. International discovery is
separately limited to Movies and Music worldwide.
"""
import discover_bd_in_new_queues as d

if __name__ == "__main__":
    d.main()
