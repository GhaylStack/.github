"""Offline checks are deliberately separate from the Docker exercise."""
from pathlib import Path
from unittest import TestCase
from unittest.mock import MagicMock, patch, call
import os

import restore_docker as check


class DockerRecovery(TestCase):
    def test_one_local_port(self):
        self.assertEqual(check.loopback_port('127.0.0.1:38218\n'),38218)
        for value in ['127.0.0.1:0','127.0.0.1:99999','0.0.0.0:8080','::1:80',
                      '127.0.0.1:81\n127.0.0.1:82']:
            with self.subTest(value=value), self.assertRaises(ValueError):
                check.loopback_port(value)

    def test_reject_remote_context(self):
        with patch.dict(os.environ,{},clear=True), patch.object(check,'docker',return_value=b'ssh://remote') as cli:
            with self.assertRaises(ValueError):
                check.local_engine()
            self.assertEqual(cli.call_count,1)
        with patch.dict(os.environ,{'DOCKER_HOST':'tcp://remote'}), patch.object(check,'docker') as cli:
            with self.assertRaises(ValueError):
                check.local_engine()
            cli.assert_not_called()

    def test_stop_only_the_container_created_here(self):
        with patch.object(check,'docker',side_effect=[b'c'*64,b'0.0.0.0:8080',b'']) as cli:
            with self.assertRaises(ValueError), check.temporary_database():
                self.fail('invalid database binding')
            self.assertEqual(cli.call_args,call('stop','--time=12','c'*64,wait=40))
            self.assertIn('--pull=never',cli.call_args_list[0].args)
        with patch.object(check,'docker',return_value=b'old-db') as cli:
            with self.assertRaises(RuntimeError), check.temporary_database():
                self.fail('unexpected database')
            self.assertEqual(cli.call_count,1)

    def test_verified_restore_is_required(self):
        instances = [MagicMock(),MagicMock()]
        for i,instance in enumerate(instances):
            instance.__enter__.return_value = ('instance'+str(i),'ephemeral')
        with patch.object(check,'temporary_database',side_effect=instances), \
             patch.object(check,'server') as server, \
             patch.object(check,'db_command',return_value=b'PGDMPmock') as database, \
             patch.object(check,'check_record') as read:
            api=server.return_value.__enter__.return_value
            api.seed.return_value=('/record','title')
            result=check.exercise('stack',Path('checkout'))
            self.assertTrue(result['restored_record_verified'])
            api.call.assert_called_once_with('/record',expected=401)
            self.assertEqual(api.login.call_count,2)
            self.assertEqual(read.call_count,2)
            self.assertEqual(database.call_args.args[:2],('instance1','pg_restore'))
            self.assertEqual(database.call_args.kwargs['stdin'],b'PGDMPmock')
            self.assertIn('--exit-on-error',database.call_args.args)
