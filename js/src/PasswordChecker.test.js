import { test, describe } from 'node:test';
import assert from 'node:assert';
import { checkPassword } from './PasswordChecker.js';

describe('PasswordChecker', () => {
    test('should return false for non-string input', () => {
        assert.strictEqual(checkPassword(12345), false);
    });

    test('should return false for password shorter than 8 characters', () => {
        assert.strictEqual(checkPassword('Abc1@'), false);
    });

    test('should return false for password without uppercase', () => {
        assert.strictEqual(checkPassword('abcdefgh1@'), false);
    });

    test('should return false for password without lowercase', () => {
        assert.strictEqual(checkPassword('ABCDEFGH1@'), false);
    });

    test('should return false for password without number', () => {
        assert.strictEqual(checkPassword('Abcdefgh@'), false);
    });

    test('should return false for password without special character', () => {
        assert.strictEqual(checkPassword('Abcdefgh1'), false);
    });

    test('should return true for valid password', () => {
        assert.strictEqual(checkPassword('MySuperSecureP@ssw0rd'), true);
    });

    test('should return false for password with exclamation mark', () => {
        assert.strictEqual(checkPassword('MyPassword1!'), false);
    });
});
