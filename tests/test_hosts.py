#  This file is part of parallel-ssh.
#  Copyright (C) 2014-2025 Panos Kittenis.
#  Copyright (C) 2014-2025 parallel-ssh Contributors.
#
#  This library is free software; you can redistribute it and/or
#  modify it under the terms of the GNU Lesser General Public
#  License as published by the Free Software Foundation, version 2.1.
#
#  This library is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
#  Lesser General Public License for more details.
#
#  You should have received a copy of the GNU Lesser General Public
#  License along with this library; if not, write to the Free Software
#  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA  02110-1301  USA


import unittest

from gevent.event import AsyncResult

from pssh.clients.base.parallel import BaseParallelSSHClient
from pssh.output import HostOutput


class TestHosts(unittest.TestCase):

    def test_collect_output_with_keys_view(self):
        hosts = {'first': 1, 'second': 2}
        client = BaseParallelSSHClient(hosts.keys())
        success, failure = AsyncResult(), AsyncResult()
        first = HostOutput('first', None, None, None)
        success.set(first)
        error = ValueError()
        failure.set_exception(error)
        output = client.get_last_output([success, failure])
        self.assertIs(output[0], first)
        self.assertEqual(output[1].host, 'second')
        self.assertIs(output[1].exception, error)

    def test_reassign_hosts_from_values_view(self):
        client = BaseParallelSSHClient(['old'])
        hosts = {1: 'first', 2: 'second', 3: 'first'}
        client.hosts = hosts.values()
        hosts.clear()
        self.assertEqual(client.hosts, ['first', 'second', 'first'])

    def test_sequences_are_kept(self):
        hosts = ['first', 'second']
        client = BaseParallelSSHClient(hosts)
        self.assertIs(client.hosts, hosts)
        pair = tuple(hosts)
        client.hosts = pair
        self.assertIs(client.hosts, pair)
