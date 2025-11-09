# Responsible Vulnerability Disclosure Guide
## Multi-Vendor Security Reporting Reference

This comprehensive guide covers responsible disclosure practices for major technology vendors including Microsoft, Apple, Google, and others.

---

## Table of Contents

1. [General Principles](#general-principles)
2. [Microsoft (Windows)](#microsoft-windows)
3. [Apple (macOS, iOS)](#apple-macos-ios)
4. [Google (Chrome, Android)](#google-chrome-android)
5. [Linux Distributions](#linux-distributions)
6. [Other Major Vendors](#other-major-vendors)
7. [Vulnerability Report Template](#vulnerability-report-template)
8. [Legal Considerations](#legal-considerations)

---

## General Principles

### The Coordinated Disclosure Process

**Standard Timeline: 90 Days**

1. **Discovery** (Day 0)
   - Identify and confirm the vulnerability
   - Assess severity and impact
   - Document thoroughly

2. **Initial Report** (Day 1-3)
   - Contact vendor security team
   - Provide detailed technical report
   - Request acknowledgment

3. **Vendor Response** (Day 3-7)
   - Vendor acknowledges receipt
   - Assigns tracking ID
   - Begins investigation

4. **Collaboration** (Day 7-60)
   - Answer vendor questions
   - Provide additional details if needed
   - Discuss mitigation strategies

5. **Fix Development** (Day 30-90)
   - Vendor develops patch
   - Internal testing
   - Prepare security bulletin

6. **Public Disclosure** (Day 90+)
   - Vendor releases patch
   - Security advisory published
   - Researcher may publish details
   - Credit given to researcher

### Core Ethical Principles

✅ **DO:**
- Test only on systems you own or have written permission to test
- Report vulnerabilities to vendors first
- Allow reasonable time for fixes (90 days standard)
- Protect user privacy and data
- Act in good faith to improve security

❌ **DON'T:**
- Exploit vulnerabilities for personal gain
- Access or modify user data
- Sell vulnerabilities to bad actors
- Publicly disclose before vendor has patched
- Test on production systems without permission

---

## Microsoft (Windows)

### Overview

Microsoft operates the **Microsoft Security Response Center (MSRC)** for vulnerability reports.

### Contact Information

| Channel | Details |
|---------|---------|
| **Primary Email** | secure@microsoft.com |
| **Reporting Portal** | https://msrc.microsoft.com/report |
| **PGP Key** | Available at https://www.microsoft.com/en-us/msrc/pgp-key-msrc |
| **Bug Bounty** | https://www.microsoft.com/en-us/msrc/bounty |

### Scope

**In Scope:**
- Windows OS (all supported versions)
- Windows Server
- Microsoft Edge
- Office Suite
- Azure services
- Visual Studio
- .NET Framework
- Xbox (console and services)
- Microsoft 365

**Out of Scope:**
- End-of-life products (check support.microsoft.com)
- Third-party applications on Microsoft Store
- Social engineering attacks
- Physical attacks

### Bug Bounty Rewards

| Program | Reward Range | Focus |
|---------|--------------|-------|
| **Windows** | $500 - $250,000 | OS vulnerabilities, Hyper-V escapes |
| **Azure** | $300 - $300,000 | Cloud infrastructure, container escapes |
| **Edge** | $1,000 - $30,000 | Browser vulnerabilities, sandbox escapes |
| **Microsoft 365** | $500 - $15,000 | Office apps, cloud services |
| **Xbox** | $500 - $20,000 | Console security, game platform |

**Bonus Multipliers:**
- High-quality report: +10-20%
- Functional exploit: Up to 2x
- Exceptional findings: Up to 3x

### Reporting Process

1. **Submit via Portal**: https://msrc.microsoft.com/create-report
   - Fill out the vulnerability submission form
   - Include technical details, PoC, impact assessment
   - Upload supporting files if needed

2. **Email Alternative**: secure@microsoft.com
   - Subject: "Security Vulnerability Report: [Component]"
   - Include all technical details
   - Use PGP encryption for sensitive info

3. **What to Include**:
   - **Title**: Clear, concise description
   - **Product & Version**: Specific version numbers
   - **Vulnerability Type**: Buffer overflow, XSS, etc.
   - **Impact**: What can an attacker do?
   - **Reproduction Steps**: Detailed, numbered steps
   - **Proof of Concept**: Code or video demonstration
   - **Suggested Fix**: If you have one
   - **Your Contact Info**: Name, email, Twitter/GitHub

4. **Expected Response**:
   - **Initial Acknowledgment**: 24-48 hours
   - **Case Number**: Assigned within 1 week
   - **Updates**: Every 2-4 weeks
   - **Fix Timeline**: 60-120 days average
   - **Bounty Payment**: Within 30 days of fix release (if eligible)

### Example Report Structure

```
Subject: Security Vulnerability Report: Windows Kernel Privilege Escalation

[SUMMARY]
A buffer overflow vulnerability in the Windows kernel allows local privilege
escalation to SYSTEM.

[TECHNICAL DETAILS]
Product: Windows 10/11 (all versions up to 22H2)
Component: win32k.sys
Vulnerability Type: Stack-based buffer overflow
CVSSv3: 7.8 (High) - AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H

[IMPACT]
A local attacker with low privileges can execute arbitrary code as SYSTEM,
gaining full control of the machine.

[REPRODUCTION STEPS]
1. Compile the attached PoC code
2. Run as standard user
3. Observe privilege escalation to SYSTEM

[PROOF OF CONCEPT]
[Attach code or provide GitHub gist link]

[SUGGESTED FIX]
Implement proper bounds checking in the NtUserDoSomething syscall handler.

[REPORTER INFO]
Name: [Your Name]
Email: [Your Email]
Twitter: @yourusername
```

### Microsoft-Specific Tips

- **Preferred Format**: Use the online portal when possible
- **NDA**: Microsoft may offer an NDA for certain findings
- **Duplicates**: If it's a duplicate, you'll be notified quickly
- **Windows Insider**: Test on Insider builds for early discovery
- **Hyper-V**: Escapes from Hyper-V VMs have high bounties

---

## Apple (macOS, iOS)

### Overview

Apple operates a **Security Bounty Program** for qualifying vulnerabilities.

### Contact Information

| Channel | Details |
|---------|---------|
| **Primary Email** | product-security@apple.com |
| **Reporting Portal** | https://support.apple.com/en-us/HT201220 |
| **Bug Bounty** | https://developer.apple.com/security-bounty/ |
| **Security Updates** | https://support.apple.com/en-us/HT201222 |

### Scope

**In Scope:**
- macOS (all supported versions)
- iOS / iPadOS
- watchOS
- tvOS
- Safari
- iCloud
- Apple services (Apple ID, iMessage, FaceTime)

**Out of Scope:**
- Jailbroken devices
- Beta software (unless Bounty participant)
- Third-party apps from App Store
- Social engineering

### Bug Bounty Rewards

| Category | Reward Range | Description |
|----------|--------------|-------------|
| **Zero-Click Kernel RCE** | $1,000,000+ | No user interaction, full device compromise |
| **Zero-Click iMessage RCE** | $500,000 - $1,000,000 | Network-based, no user interaction |
| **One-Click Kernel RCE** | $250,000 - $500,000 | Requires minimal user interaction |
| **Sandbox Escape** | $100,000 - $250,000 | Break out of app sandbox |
| **Authentication Bypass** | $25,000 - $100,000 | Bypass lock screen, iCloud security |
| **Information Disclosure** | $5,000 - $50,000 | Access sensitive user data |

**Bonus Multipliers:**
- **Research Device**: 50% bonus for using Security Research Device
- **Beta OS**: 50% bonus for finding in beta before public release

### Reporting Process

1. **Email**: product-security@apple.com
   - Subject: "Security Vulnerability Report: [Product/Component]"
   - Include detailed technical information
   - Apple will respond with next steps

2. **Security Research Device** (Bounty participants):
   - Apply at https://developer.apple.com/security-bounty/requirements/
   - Get access to special debug-enabled devices
   - Higher rewards for findings on these devices

3. **What to Include**:
   - **Summary**: One-paragraph overview
   - **Product/Version**: e.g., "iOS 17.1 (21B74)"
   - **Component**: e.g., "WebKit", "Kernel", "iMessage"
   - **Vulnerability Type**: Memory corruption, logic flaw, etc.
   - **Attack Scenario**: How would this be exploited?
   - **Reproduction**: Detailed steps
   - **PoC**: Code, website, video, or configuration
   - **Impact**: User data access, device compromise, etc.
   - **CVSSv3 Score**: If applicable

4. **Expected Response**:
   - **Acknowledgment**: 1-3 business days
   - **Initial Assessment**: 1-2 weeks
   - **Updates**: Monthly or on request
   - **Fix Timeline**: 60-120 days average
   - **Credit**: Listed in security advisory (if you wish)
   - **Payment**: After fix ships (Bounty program only)

### Apple-Specific Tips

- **Be Patient**: Apple's process can be slower than others
- **NDA**: Apple may send you an NDA - review carefully
- **No Duplicates**: Check recent security updates first
- **Beta Access**: Join Apple Beta Software Program
- **Research Device**: Apply for Security Research Device program
- **Public Disclosure**: Coordinate with Apple before going public

### Example Apple Report

```
To: product-security@apple.com
Subject: Security Vulnerability Report: macOS Kernel Memory Corruption

Hello Apple Security Team,

I am reporting a memory corruption vulnerability in the macOS kernel that
could allow local privilege escalation.

[SUMMARY]
A heap buffer overflow in the AppleAVD kext allows a local attacker to
execute arbitrary code in kernel mode.

[PRODUCT INFORMATION]
Product: macOS Ventura
Version: 13.6 (22G120)
Component: AppleAVD.kext (VideoDecoder)

[VULNERABILITY DETAILS]
Type: Heap buffer overflow
Location: AppleAVD::DecodeFrame()
CVSSv3: 7.8 (High)

[IMPACT]
A local attacker can achieve arbitrary kernel code execution, leading to:
- Full system compromise
- Sandbox escape
- Persistence across reboots
- Access to all user data

[REPRODUCTION]
1. Compile attached PoC code (poc.c)
2. Run: ./poc malformed_video.mp4
3. Kernel panic or code execution occurs

[PROOF OF CONCEPT]
Attached: poc.c, malformed_video.mp4

[SUGGESTED MITIGATION]
Validate frame size before memcpy() in DecodeFrame function.

[RESEARCHER INFO]
Name: [Your Name]
Email: [Your Email]
GitHub: github.com/yourname

I am willing to coordinate disclosure and would appreciate credit in the
security advisory. I am also interested in the Security Bounty program if
this qualifies.

Thank you,
[Your Name]
```

---

## Google (Chrome, Android)

### Overview

Google operates multiple bug bounty programs through their **Vulnerability Reward Program (VRP)**.

### Contact Information

| Program | Contact | Portal |
|---------|---------|--------|
| **General** | security@google.com | https://bughunters.google.com/ |
| **Chrome** | chrome-security@google.com | https://bughunters.google.com/report |
| **Android** | security@android.com | https://source.android.com/security/overview/updates-resources |
| **Google Play** | - | https://hackerone.com/googleplay |

### Scope

**In Scope:**
- Chrome / Chromium browser
- Android OS
- Google web services (Search, Gmail, Drive, etc.)
- Google Cloud Platform
- Google Workspace
- Google Home / Nest devices

**Out of Scope:**
- Third-party Chrome extensions
- Third-party Android apps
- Non-Google domains
- Social engineering

### Bug Bounty Rewards

#### Chrome VRP

| Category | Reward Range |
|----------|--------------|
| **Renderer RCE** | $10,000 - $30,000 |
| **Sandbox Escape** | $30,000 - $100,000 |
| **Full Chain** | $50,000 - $150,000 |
| **Use-After-Free** | $1,000 - $10,000 |
| **XSS in Google Sites** | $500 - $7,500 |

#### Android VRP

| Category | Reward Range |
|----------|--------------|
| **Kernel Exploitation** | $30,000 - $150,000 |
| **TEE Compromise** | $50,000 - $250,000 |
| **Remote Lock Screen Bypass** | $10,000 - $50,000 |
| **Local Privilege Escalation** | $5,000 - $30,000 |

#### Titan M (Pixel Phones)

| Category | Reward Range |
|----------|--------------|
| **TEE Compromise** | $50,000 - $250,000 |
| **Bootloader Unlock** | $50,000 - $200,000 |

**Bonus Multipliers:**
- **High-Quality Report**: +20%
- **Functional Exploit**: +50%
- **Patch Provided**: +20%

### Reporting Process

1. **Chrome Browser**:
   - Use: https://bugs.chromium.org/p/chromium/issues/entry?template=Security%20Bug
   - Mark as "Security" issue
   - Provide reduction (minimal PoC)
   - Include crash traces

2. **Android**:
   - Email: security@android.com
   - Include device model, Android version, security patch level
   - Provide reproduction steps and PoC

3. **Google Services**:
   - Use: https://bughunters.google.com/report
   - Select affected product
   - Provide detailed steps and screenshots

4. **What to Include**:
   - **Title**: Descriptive, concise
   - **Product & Version**: Specific version numbers
   - **Vulnerability Type**: Memory corruption, logic bug, etc.
   - **Attack Scenario**: How is this exploited?
   - **Reproduction**: Step-by-step
   - **PoC**: Code, URL, APK, video
   - **Impact**: Data theft, code execution, etc.
   - **Environment**: OS, device model (for Android)

5. **Expected Response**:
   - **Acknowledgment**: 2-5 business days
   - **Triage**: 1-2 weeks
   - **Bounty Decision**: 2-4 weeks after fix
   - **Fix Timeline**: Varies (30-90 days typical)
   - **Payment**: After fix verification

### Google-Specific Tips

- **Reproducibility**: Google requires reliable reproduction
- **Minimize PoC**: Reduce to simplest case
- **Chromium Source**: Reference specific source files/lines
- **Android Patches**: Check latest security patches
- **Duplicate Check**: Search existing Chromium bugs first
- **Public Disclosure**: Wait for fix + 14 days

### Example Chrome Report

```
Title: Use-After-Free in Blink DOM Manipulation

[SUMMARY]
A use-after-free vulnerability in Blink's DOM tree manipulation can lead to
remote code execution when visiting a malicious website.

[PRODUCT]
Chrome Version: 119.0.6045.159
Platform: Windows 10 64-bit
Commit: [chromium git hash if known]

[VULNERABILITY TYPE]
Use-After-Free in third_party/blink/renderer/core/dom/node.cc

[ATTACK SCENARIO]
An attacker can craft a malicious webpage that triggers UAF when user visits,
potentially leading to arbitrary code execution in the renderer process.

[REPRODUCTION]
1. Navigate to: http://attacker.com/poc.html
2. Click anywhere on the page
3. Observe crash or code execution

[PROOF OF CONCEPT]
<!DOCTYPE html>
<html>
<body>
<script>
// Trigger UAF
let div = document.createElement('div');
document.body.appendChild(div);
div.remove();
// Access freed memory
div.innerHTML = '<img src=x onerror=alert(1)>';
</script>
</body>
</html>

[CRASH TRACE]
==1234==ERROR: AddressSanitizer: heap-use-after-free
[Include full ASAN trace]

[IMPACT]
- Remote code execution in renderer (sandboxed)
- Potential for sandbox escape if chained
- Affects all Chrome users

[CVSS]
CVSSv3: 8.8 (High)
Vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:H/I:H/A:H

[SUGGESTED FIX]
Add reference counting check before accessing Node in RemoveChild().

Thank you,
[Your Name]
```

---

## Linux Distributions

### Overview

Linux vulnerabilities should be reported to the specific distribution's security team.

### Major Distributions

#### Ubuntu / Canonical

| Channel | Details |
|---------|---------|
| **Email** | security@ubuntu.com |
| **Portal** | https://ubuntu.com/security/disclosure-policy |
| **Launchpad** | https://bugs.launchpad.net/ubuntu/+filebug |

#### Red Hat / Fedora

| Channel | Details |
|---------|---------|
| **Email** | secalert@redhat.com |
| **Portal** | https://access.redhat.com/security/team/contact |
| **Bugzilla** | https://bugzilla.redhat.com/ |

#### Debian

| Channel | Details |
|---------|---------|
| **Email** | security@debian.org |
| **Portal** | https://www.debian.org/security/ |
| **Team** | team@security.debian.org |

#### Linux Kernel

| Channel | Details |
|---------|---------|
| **Email** | security@kernel.org |
| **Documentation** | https://www.kernel.org/doc/html/latest/process/security-bugs.html |

### Reporting Process

1. **Identify Component**:
   - Kernel bug: security@kernel.org
   - Package bug: Distribution security team
   - Upstream bug: Contact upstream maintainer

2. **Email Report**:
   - Use PGP encryption if possible
   - Include all technical details
   - Specify affected versions

3. **Expected Response**:
   - Acknowledgment: 1-7 days
   - Fix timeline: 30-60 days
   - CVE assignment: Automated in most cases

4. **No Bounties** (usually):
   - Most Linux distributions don't offer bounties
   - Community recognition is primary reward
   - Red Hat has limited bounty program

---

## Other Major Vendors

### Mozilla (Firefox)

| Channel | Details |
|---------|---------|
| **Email** | security@mozilla.org |
| **Bugzilla** | https://bugzilla.mozilla.org/ |
| **Bounty** | $500 - $10,000 |

### Oracle

| Channel | Details |
|---------|---------|
| **Email** | secalert_us@oracle.com |
| **Portal** | https://www.oracle.com/corporate/security-practices/assurance/vulnerability/reporting.html |

### Adobe

| Channel | Details |
|---------|---------|
| **Email** | psirt@adobe.com |
| **Portal** | https://helpx.adobe.com/security/alertus.html |
| **Bounty** | Via HackerOne |

### Intel

| Channel | Details |
|---------|---------|
| **Email** | secure@intel.com |
| **Portal** | https://www.intel.com/content/www/us/en/security-center/default.html |
| **Bounty** | $500 - $100,000+ |

### AMD

| Channel | Details |
|---------|---------|
| **Email** | psirt@amd.com |
| **Portal** | https://www.amd.com/en/corporate/product-security |

---

## Vulnerability Report Template

### Universal Template

```
Subject: Security Vulnerability Report: [Product/Component]

SUMMARY
--------
[1-2 sentence description of the vulnerability]

PRODUCT INFORMATION
-------------------
Product Name: [e.g., Windows 10, Chrome, macOS]
Version: [specific version number]
Component: [affected component/library]
Architecture: [x64, ARM, etc.]

VULNERABILITY DETAILS
---------------------
Type: [Buffer Overflow, XSS, Authentication Bypass, etc.]
Location: [file, function, line number if known]
CVSSv3 Score: [calculated score]
CVSSv3 Vector: [e.g., CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H]

IMPACT
------
[Describe what an attacker can do]
- [Impact point 1]
- [Impact point 2]
- [Impact point 3]

ATTACK SCENARIO
---------------
1. [Attacker action 1]
2. [Attacker action 2]
3. [Result]

REPRODUCTION STEPS
------------------
Prerequisites:
- [Requirement 1]
- [Requirement 2]

Steps:
1. [Detailed step 1]
2. [Detailed step 2]
3. [Expected result]

PROOF OF CONCEPT
-----------------
[Code, screenshots, video link, or attached files]

SUGGESTED MITIGATION
--------------------
[Your recommendation for fixing the issue]

TIMELINE
--------
Discovery Date: [YYYY-MM-DD]
Report Date: [YYYY-MM-DD]
Proposed Disclosure: [YYYY-MM-DD] (90 days from report)

RESEARCHER INFORMATION
----------------------
Name: [Your Name]
Email: [Your Email]
Organization: [If applicable]
Website/Twitter: [Optional]

I commit to:
- Keeping this vulnerability confidential until patched
- Coordinating disclosure with your security team
- Not exploiting this vulnerability maliciously
```

---

## Legal Considerations

### Safe Harbor Policies

Most major vendors have "safe harbor" policies protecting good-faith security researchers:

**Microsoft**: https://www.microsoft.com/en-us/msrc/bounty-safe-harbor
**Google**: https://bughunters.google.com/about/rules/6625378258649088/google-and-alphabet-vulnerability-reward-program-vrp-rules#elegibility
**Apple**: Part of Security Bounty terms

### What Safe Harbor Covers

✅ **Protected Activities:**
- Testing on your own accounts/devices
- Automated security scanning
- Testing with authorization
- Responsible disclosure
- Good-faith research

❌ **NOT Protected:**
- Social engineering
- Denial of service attacks
- Accessing others' data
- Mass exploitation
- Public disclosure before patch

### Legal Risks

**Computer Fraud and Abuse Act (CFAA)** - USA:
- Only test authorized systems
- Safe harbor provides protection
- Still be cautious

**GDPR** - Europe:
- Respect user privacy
- Don't access personal data
- Report data breaches

**Other Jurisdictions**:
- Research local laws
- When in doubt, ask legal counsel

---

## Best Practices Summary

### Before Testing

1. ✅ Read vendor's security policy
2. ✅ Understand scope (in/out)
3. ✅ Use your own test systems
4. ✅ Document everything
5. ✅ Understand safe harbor terms

### During Testing

1. ✅ Test only authorized systems
2. ✅ Minimize impact (no DoS)
3. ✅ Don't access user data
4. ✅ Keep detailed notes
5. ✅ Stop if you find something serious

### After Discovery

1. ✅ Document thoroughly
2. ✅ Report to vendor immediately
3. ✅ Give vendor time to fix (90 days)
4. ✅ Respond to vendor questions
5. ✅ Coordinate public disclosure
6. ✅ Never sell to bad actors

---

## Resources

### Disclosure Guidelines
- **ISO 29147**: Vulnerability disclosure
- **ISO 30111**: Vulnerability handling processes
- **CERT Guide**: https://vuls.cert.org/confluence/display/CVD/

### CVE Assignment
- **MITRE**: https://cveform.mitre.org/
- **DWF**: https://github.com/distributedweaknessfiling/DWF-Documentation

### Scoring
- **CVSS Calculator**: https://www.first.org/cvss/calculator/3.1
- **OWASP Risk Rating**: https://owasp.org/www-community/OWASP_Risk_Rating_Methodology

### Learning
- **HackerOne Hacktivity**: https://hackerone.com/hacktivity
- **Google VRP**: https://bughunters.google.com/learn
- **PortSwigger Web Security Academy**: https://portswigger.net/web-security

---

## Conclusion

Responsible disclosure is a cornerstone of the security community. By following these guidelines and working cooperatively with vendors, you help make software safer for everyone.

**Remember:**
- Test only with authorization
- Report vulnerabilities privately first
- Give vendors time to fix
- Act in good faith
- Protect user privacy

**Your research makes the digital world safer. Thank you for being a responsible security researcher.**

---

*Last Updated: 2024*
*This guide is for educational purposes only.*
